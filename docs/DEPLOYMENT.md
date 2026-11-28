# Render 部署流程

既有服務使用原本的 GitHub repository 與 main 分支。保留現有環境變數與資料庫連線，不重新建立服務。

目前 Procfile 的啟動指令：
```sh
gunicorn --worker-class gthread --workers 1 --threads 100 --timeout 120 app:app
```

1. 將本次修改 commit 並 push 到 main（多人開發可先經 PR 合併）。
2. 開啟 Render 既有 Web Service，查看 Events 與 Logs。
3. 若未自動部署，選擇 Manual Deploy / Deploy latest commit。
4. 確認部署成功，測試首頁、登入及 /api/health。
5. 若失敗，先閱讀 Logs；必要時回復先前可用版本。程式回復不等於資料庫還原。

本節點不需要修改環境變數或執行資料庫遷移。
