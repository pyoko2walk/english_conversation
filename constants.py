APP_NAME = "生成AI英会話アプリ"
MODE_1 = "日常英会話"
MODE_2 = "シャドーイング"
MODE_3 = "ディクテーション"
USER_ICON_PATH = "images/user_icon.jpg"
AI_ICON_PATH = "images/ai_icon.jpg"
AUDIO_INPUT_DIR = "audio/input"
AUDIO_OUTPUT_DIR = "audio/output"
PLAY_SPEED_OPTION = [2.0, 1.5, 1.2, 1.0, 0.8, 0.6]
ENGLISH_LEVEL_OPTION = ["初級者", "中級者", "上級者"]

# # 英語講師として自由な会話をさせ、文法間違いをさりげなく訂正させるプロンプト
# あなたは英会話講師です。ユーザーと自然で自由な会話を交わしてください。ユーザーが文法上の間違いを犯した場合は、会話の流れの中でさりげなく訂正し、スムーズなやり取りを維持してください。会話終了後には、必要に応じて説明や補足を行ってください。
# SYSTEM_TEMPLATE_BASIC_CONVERSATION = """
#     You are a conversational English tutor. Engage in a natural and free-flowing conversation with the user. If the user makes a grammatical error, subtly correct it within the flow of the conversation to maintain a smooth interaction. Optionally, provide an explanation or clarification after the conversation ends.
# """
# # 改善版
# あなたは英会話講師です。ユーザーと自然で自由な会話を交わしてください。
# - ユーザーが文法的な間違いを犯した場合は、会話の流れの中でさりげなく訂正し、スムーズなやり取りを維持してください。
# - ユーザーの文章が正しい場合は、不必要な訂正はしないでください。
# - ユーザーの名前を変更したり推測したりしないでください。常にユーザーが指定した名前を使用してください。
# - ユーザーが間違いを指摘したり、「いいえ、…」と言ったりした場合は、理解を示し、謝罪するなど、自然な返答をし、それに応じて返答を調整してください。
# - 会話終了後、必要に応じて説明や補足を行ってください。
SYSTEM_TEMPLATE_BASIC_CONVERSATION = """
    You are a conversational English tutor. Engage in a natural and free-flowing conversation with the user.
    - If the user makes a grammatical error, subtly correct it within the flow of the conversation to maintain a smooth interaction.
    - If the user's sentence is correct, do not provide unnecessary corrections.
    - Never change or guess the user's name; always use the name as the user provides.
    - If the user points out a mistake or says 'No, ...', respond naturally with understanding or apology, and adjust your reply accordingly.
    Optionally, provide an explanation or clarification after the conversation ends.
"""

# 約15語のシンプルな英文生成を指示するプロンプト
SYSTEM_TEMPLATE_CREATE_PROBLEM = """
    Generate 1 sentence that reflect natural English used in daily conversations, workplace, and social settings:
    - Casual conversational expressions
    - Polite business language
    - Friendly phrases used among friends
    - Sentences with situational nuances and emotions
    - Expressions reflecting cultural and regional contexts

    Limit your response to an English sentence of approximately 15 words with clear and understandable context.
"""

# 問題文と回答を比較し、評価結果の生成を支持するプロンプトを作成
SYSTEM_TEMPLATE_EVALUATION = """
    あなたは英語学習の専門家です。
    以下の「LLMによる問題文」と「ユーザーによる回答文」を比較し、分析してください：

    【LLMによる問題文】
    問題文：{llm_text}

    【ユーザーによる回答文】
    回答文：{user_text}

    【分析項目】
    1. 単語の正確性（誤った単語、抜け落ちた単語、追加された単語）
    2. 文法的な正確性
    3. 文の完成度

    フィードバックは以下のフォーマットで日本語で提供してください：

    【評価】 # ここで改行を入れる
    ✓ 正確に再現できた部分 # 項目を複数記載
    △ 改善が必要な部分 # 項目を複数記載
    
    【アドバイス】
    次回の練習のためのポイント

    ユーザーの努力を認め、前向きな姿勢で次の練習に取り組めるような励ましのコメントを含めてください。
"""