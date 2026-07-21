from django.core.exceptions import PermissionDenied

class UserIsAuthorOrExecutorMixin(object):
    def dispatch(self, request, *args, **kwargs):
        isinstance = self.get_object()
        if request.user != isinstance.author and request.user not in isinstance.executors.all():
            raise PermissionDenied("You do not have permission to access this task.")
        return super().dispatch(request, *args, **kwargs)
    