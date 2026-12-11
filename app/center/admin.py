# # admin.py：把資料表註冊到 Django 內建的管理後台（/admin/）
# # 註冊之後，就能在後台用網頁新增、修改、刪除這張表的資料，不用自己寫畫面。

# # 匯入 Django 管理後台的模組
# from django.contrib import admin

# # 從同一個 app 的 models.py 匯入 Department（開頭的「.」代表「同一個資料夾」）
# from .models import Department


# # @admin.register(Department)：把 Department 註冊到後台
# # 下面的 DepartmentAdmin 用來設定這張表在後台要怎麼顯示
# @admin.register(Department)
# class DepartmentAdmin(admin.ModelAdmin):
#     # list_display：後台清單頁要顯示哪些欄位（名稱要跟 models.py 的欄位名稱一樣）
#     list_display = ["code", "name", "created_at"]

from .models import Departments, Product
from django.contrib import admin

@admin.register(Departments)
class DepartmentsAdmin(admin.ModelAdmin):
    list_display = ["code", "name", "created_at"]

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ["name", "is_active", "created_at"]