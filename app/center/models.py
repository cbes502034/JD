# models.py：定義資料表（MTV 的 M）
# 這裡的每一個 class 對應資料庫裡的一張表；改了這個檔案之後，
# 要執行 makemigrations（產生變更紀錄）和 migrate（真的改資料庫），資料庫才會跟著變。

# 匯入 Django 的 models 模組，裡面有 Model（資料表的基底類別）和各種欄位型別
from django.db import models

# 公司各部門
class Departments(models.Model):
    code = models.CharField("部門代碼", max_length=20, unique=True)
    name = models.CharField("部門名稱", max_length=50, unique=True)
    created_at = models.DateTimeField("建立時間", auto_now_add=True)
    is_active = models.BooleanField("是否啟用", default=False)

    class Meta:
        ordering = ["code"]
        verbose_name = "部門"
        verbose_name_plural = "部門"

    def __str__(self):
        return f"{self.code} {self.name}"

# 產品
# 產品
class Product(models.Model):
    name = models.CharField("產品名稱", max_length=50)
    created_at = models.DateTimeField("建立時間", auto_now_add=True)
    is_active = models.BooleanField("是否啟用", default=False)

    class Meta:
        ordering = ["id"]
        verbose_name = "產品"
        verbose_name_plural = "產品"

    def __str__(self):
        return self.name
        
