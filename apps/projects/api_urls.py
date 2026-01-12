from rest_framework.routers import DefaultRouter
from .api_views import ProjectViewSet, UnitViewSet

router = DefaultRouter()
router.register('projects', ProjectViewSet)
router.register('units', UnitViewSet)

urlpatterns = router.urls
