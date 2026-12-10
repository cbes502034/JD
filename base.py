"""資料庫連線：從 .env 讀 PostgreSQL 設定，提供 cursor（psycopg 3）。

用法：
    from base import get_cursor

    with get_cursor() as cur:
        cur.execute("SELECT 1")
        print(cur.fetchone())
"""
import os
from contextlib import contextmanager
from pathlib import Path

import psycopg

ENV_FILE = Path(__file__).resolve().parent / ".env"
HOST = "localhost"   # compose.yml 把容器的 5432 對到本機
PORT = 5432


def load_env(path=ENV_FILE):
    """讀 .env 的 KEY=VALUE 進環境變數；已經設定的環境變數優先，不覆蓋。"""
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip())


def connect():
    """開一條新連線（帳密來自 .env 的 POSTGRES_USER／POSTGRES_PASSWORD／POSTGRES_DB）。"""
    load_env()
    return psycopg.connect(
        host=HOST,
        port=PORT,
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


@contextmanager
def get_cursor():
    """with get_cursor() as cur: ...
    區塊正常結束 → commit；發生例外 → rollback；最後一定關閉 cursor 與連線。"""
    with connect() as conn:
        with conn.cursor() as cur:
            yield cur


if __name__ == "__main__":
    # 測試用：寫入一筆，再用「另一條新連線」讀回來。
    # 新連線讀得到，才代表資料真的 commit 進資料庫，不是只留在原本那條連線的交易裡。
    # 執行：.venv\Scripts\python.exe base.py（需要先 docker compose up -d）

    # ① 第一條連線：建表、寫入一筆
    with get_cursor() as cur:
        cur.execute("""
            CREATE TABLE IF NOT EXISTS smoke_test (
                id         SERIAL PRIMARY KEY,
                note       TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT now()
            )
        """)
        cur.execute("INSERT INTO smoke_test (note) VALUES (%s) RETURNING id", ("hello from base.py",))
        new_id = cur.fetchone()[0]
        print(f"① 寫入完成，id = {new_id}")
    # 離開 with → commit，關掉這條連線

    # ② 第二條連線：讀回剛剛那筆
    with get_cursor() as cur:
        cur.execute("SELECT id, note, created_at FROM smoke_test WHERE id = %s", (new_id,))
        row = cur.fetchone()
        cur.execute("SELECT count(*) FROM smoke_test")
        total = cur.fetchone()[0]

    if row is None:
        print("② 失敗：新連線讀不到剛寫入的資料")
    else:
        print(f"② 新連線讀回：id={row[0]}, note={row[1]!r}, created_at={row[2]}")
        print(f"   smoke_test 目前共 {total} 筆（每執行一次加 1）")
