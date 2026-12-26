from rest_framework.permissions import BasePermission


class IsOwnerOrReadOnly(BasePermission):
    def has_permission(self, request, view):

        if request.method in ['GET', 'HEAD', 'OPTIONS']:
            return True

        if request.method == 'POST':
            return (request.user.is_authenticated and request.user.username == view.kwargs.get('username'))

        return False


class fornormal(BasePermission):
    def has_permission(self, request, view):
        if request.method in ['GET','HEAD','OPTION']:
            return True
        if request.method == 'POSR':
            return (request.user.is_authenticated == request.user.username)
            

        return super().has_permission(request, view)
    