from django.shortcuts import render
from center.models import Product

# Create your views here.

def product_list(request):
    """產品查詢頁：輸入產品名稱、按「搜尋」，顯示查到的產品。"""
    # request.GET：網址 ? 後面的參數，例如 /products/?q=螺絲
    # .get("q", "")：取出輸入框（name="q"）的內容；沒有輸入時給空字串
    q = request.GET.get("q", "")

    # 從資料庫查名稱「完全等於」輸入內容的產品
    # 等同於 SQL：SELECT * FROM center_product WHERE name = '輸入的字' ORDER BY id
    products = Product.objects.filter(name=q)

    # 交給 center/templates/center/product_list.html 畫成畫面
    return render(request, "product/product_list.html", {
        "products": products,   # 查到的產品
        "keyword": q,           # 讓輸入框保留剛才輸入的字
    })