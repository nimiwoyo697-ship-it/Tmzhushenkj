import httpx

# --- 核心配置 ---
API_KEY = "sk-qxIr1biYpy9Y07u5cavckQ0AYBq1KSxDbZ0LwIec5IpNGVjJ"
URL = "https://api.viviai.cc/v1/chat/completions"

PLAYER = {
    "attr": {"力": 10, "敏": 10, "体": 10, "智": 10},
    "blood": "人类 (None)",
    "items": [],
    "wallet": {"点数": 100, "勋章": "无"},
    "rank": "初见者 (D)"
}

history = []

def get_ai_response(user_input):
    sys_logic = f"""你是【轮回乐园】的绝对冷血主神。
    当前档案: {PLAYER}
    
    【核心结算准则】
    1. 严禁数值膨胀：D级副本绝对禁止掉落A级及以上物品/血统。
    2. 使用门槛：所有C级及以上物品必须标注[使用要求](如:力量30点)。属性不足者装备后将获得[严重负面状态]。
    3. 评分奖励：EX(12点属性), SSS(10点), SS(9点), S(8点), A(6点), B(4点), C(2点)。
    4. 拆解机制：高阶装备可拆解为[灵魂精魄]，用于提升低阶血统。
    5. 乐园集市：支持玩家卖出装备换取点数。
    """
    
    messages = [{"role": "system", "content": sys_logic}]
    messages.extend(history[-12:]) 
    messages.append({"role": "user", "content": user_input})
    
    payload = {
        "model": "gpt-4o",
        "messages": messages,
        "temperature": 0.5
    }
    
    headers = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    
    with httpx.Client(verify=False) as client:
        try:
            response = client.post(URL, headers=headers, json=payload, timeout=60.0)
            res = response.json()
            answer = res['choices'][0]['message']['content']
            history.append({"role": "user", "content": user_input})
            history.append({"role": "assistant", "content": answer})
            return answer
        except Exception as e:
            return f"❌ 乐园数据流中断: {str(e)}"

print("\n=== ❖ 轮回乐园：冷血模式开启 ❖ ===")
print("“贪婪是弱者的死因，克制是强者的基石。”")
print("“当前位置：乐园大厅。你的属性极低，建议先进入低难度副本。”\n")

while True:
    cmd = input("[指令] > ")
    if cmd == "退出": break
    print(f"\n{get_ai_response(cmd)}\n")
