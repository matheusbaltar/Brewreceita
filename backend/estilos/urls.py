from rest_framework.routers import DefaultRouter
from .views import estilosViewSet

router = DefaultRouter()
router.register(r"estilos", estilosViewSet)

urlpatterns = router.urls
