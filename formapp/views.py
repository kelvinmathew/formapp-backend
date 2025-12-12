from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import FormEntry
from .serializers import FormEntrySerializer

class EntryListAPIView(APIView):
   
    def get(self, request):
        try:
            status_filter = request.data.get('status')
            
            # Filter by delete_status=0 (Active) and optional status
            queryset = FormEntry.objects.filter(delete_status=0)
            
            if status_filter == 'DRAFT':
                queryset = queryset.filter(status=0)
            elif status_filter == 'SUBMITTED':
                queryset = queryset.filter(status=1)
                
            serializer = FormEntrySerializer(queryset, many=True)
            
            return Response({
                "type": "success",
                "message": "Entries fetched successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "type": "error",
                "message": str(e),
                "data": {}
            }, status=status.HTTP_400_BAD_REQUEST)

    def post(self, request):
        try:
            serializer = FormEntrySerializer(data=request.data)
            if not serializer.is_valid():
                return Response({
                    "type": "validation_error", 
                    "message": "Validation failed", 
                    "data": serializer.errors
                }, status=status.HTTP_200_OK) 

            serializer.save()
            
            return Response({
                "type": "success",
                "message": "Entry created successfully",
                "data": serializer.data
            }, status=status.HTTP_200_OK)

        except Exception as e:
            return Response({
                "type": "error",
                "message": "Failed to create entry",
                "data": {}
            }, status=status.HTTP_400_BAD_REQUEST)


class EntryDetailAPIView(APIView):
   
    def get_object(self, pk):
        try:
            return FormEntry.objects.get(pk=pk, delete_status=0)
        except FormEntry.DoesNotExist:
            return None

    def get(self, request, pk):
        entry = self.get_object(pk)
        if not entry:
            return Response({
                "type": "error",
                "message": "Entry not found",
                "data": {}
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = FormEntrySerializer(entry)
        return Response({
            "type": "success",
            "message": "Entry fetched successfully",
            "data": serializer.data
        })

    def put(self, request, pk):
        entry = self.get_object(pk)
        if not entry:
            return Response({
                "type": "error",
                "message": "Entry not found",
                "data": {}
            }, status=status.HTTP_404_NOT_FOUND)

        serializer = FormEntrySerializer(entry, data=request.data, partial=True)
        if not serializer.is_valid():
            return Response({
                "type": "validation_error",
                "message": "Validation failed",
                "data": serializer.errors
            }, status=status.HTTP_200_OK)

        serializer.save()
        return Response({
            "type": "success",
            "message": "Entry updated successfully",
            "data": serializer.data
        })

    def delete(self, request, pk):
        entry = self.get_object(pk)
        if not entry:
            return Response({
                "type": "error",
                "message": "Entry not found",
                "data": {}
            }, status=status.HTTP_404_NOT_FOUND)

        # Soft Delete Implementation (setting delete_status = 1)
        entry.delete_status = 1
        entry.save()
        
        return Response({
            "type": "success",
            "message": "Entry deleted successfully",
            "data": {}
        }, status=status.HTTP_200_OK)


class SubmitAllDraftsAPIView(APIView):
    
    def post(self, request):
        try:
            # Update all Active Drafts (0) to Submitted (1)
            count = FormEntry.objects.filter(status=0, delete_status=0).update(status=1)
            
            return Response({
                "type": "success",
                "message": f"Submitted {count} drafts successfully",
                "data": {"count": count}
            }, status=status.HTTP_200_OK)
            
        except Exception as e:
             return Response({
                "type": "error",
                "message": "Failed to submit drafts",
                "data": {}
            }, status=status.HTTP_400_BAD_REQUEST)