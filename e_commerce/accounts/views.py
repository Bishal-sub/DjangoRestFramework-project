from rest_framework.permissions import IsAuthenticated,AllowAny
from .serializers import RegisterSerializers,ProfileSerializer
from rest_framework.generics import CreateAPIView,RetrieveDestroyAPIView
from .models import CustomUser
from rest_framework.views import APIView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework import status

class RegisterView(CreateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = RegisterSerializers
    permission_classes = [AllowAny]
    
class profileView(RetrieveDestroyAPIView):
    serializer_class = ProfileSerializer
    permission_classes = [IsAuthenticated]
    
    def get_object(self):
        return self.request.user

class LogoutView(APIView):
    permission_classes = [IsAuthenticated]
    
    def post(self,request):
        try: 
            refresh_token = request.data.get('refresh')
            token = RefreshToken(refresh_token)
            if not token:
                return Response(status=status.HTTP_400_BAD_REQUEST)
            token.blacklist()
            return Response({"message":"User logout successfully"},status=status.HTTP_205_RESET_CONTENT)
        except Exception as e:
            return Response(status=status.HTTP_400_BAD_REQUEST)
    
        
        
    
        
    