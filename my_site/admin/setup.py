from .views import UserProfileAdmin, CategoryAdmin, SubCategoryAdmin, ProductAdmin, ProductImageAdmin, ReviewAdmin
from my_site.database.db import engine
from fastapi import FastAPI
from sqladmin import Admin

def setup_admin(my_site: FastAPI):
    admin = Admin(my_site, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(CategoryAdmin)
    admin.add_view(SubCategoryAdmin)
    admin.add_view(ProductAdmin)
    admin.add_view(ProductImageAdmin)
    admin.add_view(ReviewAdmin)
