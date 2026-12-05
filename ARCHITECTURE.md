# TaleemAI Architecture

The application uses a CrewAI hierarchical crew. The Manager Agent is explicitly configured with the same Gemini LLM used by four specialist workers. Worker tools are registered in `crew/taleem_crew.py`. Streamlit pages live in `ui/`; service-level workflows live in `services/`; SQLite persistence lives in `database/`.
