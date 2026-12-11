# # views.py：處理請求的函式（MTV 的 V）
# # 網址對到這裡的函式 → 函式決定要拿什麼資料 → 交給範本（T）畫成畫面。

# # render：把「範本」和「資料」組合成網頁，回傳給瀏覽器
# from django.shortcuts import render

# # 從同一個 app 的 models.py 匯入 Department 資料表
# from .models import Department


# def department_list(request):
#     """部門清單頁。

#     request：瀏覽器送來的請求，Django 會自動傳進來，
#              裡面有網址參數、登入的使用者、是 GET 還是 POST 等資訊。
#     """
#     # 從資料庫讀出所有部門
#     # Department.objects 是 Django 自動提供的查詢工具，.all() 代表全部
#     # 等同於 SQL：SELECT * FROM center_department ORDER BY code
#     # （ORDER BY code 來自 models.py 裡 Meta 的 ordering 設定）
#     departments = Department.objects.all()

#     # render 的三個參數：
#     #   1. request：原本的請求
#     #   2. 範本路徑：Django 會到各 app 的 templates 資料夾底下找 center/department_list.html
#     #   3. 字典：要傳給範本的資料。key "departments" 就是範本裡用的變數名稱
#     return render(request, "center/department_list.html", {
#         "departments": departments,
#     })

from django.shortcuts import render
# 這一行原本只匯入 Departments；加上 Product，下面的產品清單才拿得到產品資料表
from .models import Departments, Product

def departments_list(request):
    departments = Departments.objects.all()

    return render(request, "center/department_list.html", {
        "departments": departments,
    })


