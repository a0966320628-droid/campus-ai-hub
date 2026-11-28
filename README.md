# Campus AI Hub 校園 AI 學生資訊交換系統

以 Flask 建立的校園資訊交流平台，整合公告、筆記、好友、聊天、社團、會議與 AI 助手。

## 技術架構
- Flask、Jinja2、Flask-SQLAlchemy、Flask-SocketIO
- SQLite（本機可選）、PostgreSQL（雲端）
- Gemini、RAG 與模型備援
- GitHub、Render、Gunicorn

## 專案結構
| 路徑 | 用途 |
|---|---|
| app.py | 應用程式入口 |
| config.py | 系統設定 |
| models/ | 資料模型 |
| routes/ | 網站與 API 路由 |
| services/ | 服務邏輯 |
| templates/ | 網頁模板 |
| static/ | 靜態資源 |
| tests/ | 測試 |
| scripts/ | 維護工具 |

## Windows 本機啟動（CMD）
```bat
python -m venv .venv
.venv\Scripts\activate
python -m pip install -r requirements.txt
python app.py
```
既有虛擬環境可直接啟用。新環境請參考 `.env.example` 設定；既有 `.env` 不需覆蓋。測試時避免對正式資料庫進行破壞性操作。

開啟 http://127.0.0.1:5000/

## 開發與部署
- [團隊開發規範](CONTRIBUTING.md)
- [Render 部署](docs/DEPLOYMENT.md)
- [版本紀錄](CHANGELOG.md)
