# # urls.py（center 自己的網址表）
# # startapp 不會產生這個檔案，是另外新增的。
# # 專案的網址總表 app/urls.py 會用 include('center.urls') 把這裡的網址接進去。

# # path：定義一條「網址 → view 函式」的對應
# from django.urls import path

# # 從同一個 app 匯入 views.py
# from . import views

# # urlpatterns：這個 app 所有網址的清單（名稱固定，Django 會找這個變數）
# urlpatterns = [
#     # path 的三個參數：
#     #   1. ""：網址。空字串代表「接進來的那一層本身」。
#     #      app/urls.py 是用 path('', include(...)) 接進來的，所以這裡對應首頁 /
#     #   2. views.department_list：網址對到時要執行的函式（不加括號，是把函式交給 Django）
#     #   3. name：幫這條網址取名字，之後在範本裡可以用 {% url 'department_list' %} 產生網址，
#     #      網址改了也不用到處改連結
#     path("", views.department_list, name="department_list"),
# ]

from django.urls import path

from . import views

urlpatterns = [
    path("", views.departments_list, name = "department_list"),
    # 產品清單：網址 /products/ → views.product_list
    # 最後的斜線要寫，Django 的慣例是網址結尾有 /（打 /products 也會自動轉到 /products/）
    # name="product_list"：範本裡可以用 {% url 'product_list' %} 產生這個網址
]