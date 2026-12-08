
"""Campus AI Hub: retrieval-augmented and general-knowledge AI responses."""

import logging
from services.rag_service import retrieve
from services.llm_service import generate

logger = logging.getLogger(__name__)


def answer(question, user_id):
    question = (question or "").strip()[:1000]

    if not question:
        return {
            "answer": "請輸入問題。",
            "sources": [],
            "mode": "empty"
        }

    # 搜尋校園資料
    retrieval_failed = False
    try:
        sources = retrieve(question, user_id) or []
    except Exception as exc:
        logger.warning("RAG retrieval failed: %s", type(exc).__name__)
        sources = []
        retrieval_failed = True

    # 判斷是否為公告查詢
    announcement_query = "公告" in question and any(
        t in question for t in (
            "最新", "最近", "近期", "所有", "全部",
            "有哪些", "有什麼", "列出", "列表",
            "查看", "顯示", "整理", "幾則", "幾筆"
        )
    )

    if announcement_query:
        sources = [
            s for s in sources
            if s.get("type") == "post"
        ]

    # 優先使用 Gemini 生成式回答
    try:
        generated = generate(question + ("\n（校園資料檢索暫時故障，請勿推測校園事實。）" if retrieval_failed else ""), sources)

        if generated:
            logger.info("Generative AI response succeeded")

            return {
                "answer": ("校園資料檢索暫時故障。\n" if retrieval_failed else "") + generated,
                "sources": sources,
                "mode": "gemini_or_ollama"
            }

    except Exception as exc:
        logger.warning(
            "AI generation failed: %s",
            type(exc).__name__
        )

    # Gemini 主模型與備援模型失敗後，
    # 才使用資料檢索摘要
    logger.warning("Using retrieval fallback")

    if sources:
        lines = [
            f"{i}. {d.get('title', '未命名')}："
            f"{str(d.get('excerpt') or '')[:180]}"
            for i, d in enumerate(sources, 1)
        ]

        return {
            "answer": (
                "目前生成式 AI 暫時無法使用，"
                "以下為檢索結果：\n"
                + "\n".join(lines)
            ),
            "sources": sources,
            "mode": "retrieval"
        }

    if retrieval_failed:
        return {"answer": "校園資料搜尋與生成式 AI 暫時無法使用。", "sources": [], "mode": "retrieval_error"}

    if announcement_query:
        return {
            "answer": "目前沒有找到可列出的公告。",
            "sources": [],
            "mode": "retrieval"
        }

    return {
        "answer": (
            "目前無法取得 AI 回答，"
            "也沒有找到可引用的校園資料。"
            "請稍後再試。"
        ),
        "sources": [],
        "mode": "unavailable"
    }
