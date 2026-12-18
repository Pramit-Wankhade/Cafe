from rest_framework.routers import DefaultRouter
from .api_views import ItemViewSet, TypeViewSet

router = DefaultRouter()
router.register("items", ItemViewSet)
router.register("types", TypeViewSet)

urlpatterns = router.urls
