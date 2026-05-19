"""
智能菜谱助手 - 云端版后端
改动点：
1. 从环境变量读 API Key（不再硬编码，更安全）
2. 端口从环境变量读（Render 会自动指定）
3. CORS 允许跨域（前端在 Vercel，后端在 Render，是不同域名）
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from openai import OpenAI
import os

# ============ 配置区 ============
# 从环境变量读取 API Key，本地测试时可以临时改回硬编码
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")

if not DEEPSEEK_API_KEY:
    print("⚠️ 警告：没有设置 DEEPSEEK_API_KEY 环境变量")

client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com"
)
# ================================

app = Flask(__name__)
# 允许所有来源跨域访问（生产环境可改成只允许你的 Vercel 域名）
CORS(app)


@app.route('/')
def health_check():
    """健康检查接口，访问后端首页时返回，证明服务是活的"""
    return jsonify({
        'status': 'ok',
        'message': '🍳 菜谱助手后端运行中'
    })


@app.route('/api/generate-recipe', methods=['POST'])
def generate_recipe():
    """生成菜谱核心接口"""
    try:
        data = request.json
        ingredients = data.get('ingredients', '')
        taste = data.get('taste', '不限')
        people = data.get('people', '2')
        time_limit = data.get('time', '不限')

        if not ingredients:
            return jsonify({'success': False, 'error': '请提供食材'}), 400

        prompt = f"""你是一位经验丰富的家常菜厨师。请根据以下条件，推荐一道菜并给出详细做法：

【现有食材】{ingredients}
【口味偏好】{taste}
【用餐人数】{people} 人
【烹饪时间】{time_limit}

请严格按照以下 Markdown 格式输出，不要有任何额外说明：

## 🍽️ 菜名

> 一句话介绍这道菜的特色

### 📋 所需食材
- 食材1：用量
- 食材2：用量
（用户已有的食材优先使用，需要补充的食材请标注"需购买"）

### 👨‍🍳 制作步骤
1. 第一步...
2. 第二步...
3. ...

### 💡 小贴士
- 关键技巧或注意事项

### ⏱️ 预计用时
约 X 分钟"""

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一位温暖、专业的家常菜厨师助手。"},
                {"role": "user", "content": prompt}
            ],
            temperature=0.8,
            max_tokens=1500
        )

        recipe = response.choices[0].message.content
        return jsonify({'success': True, 'recipe': recipe})

    except Exception as e:
        print(f"出错了：{e}")
        return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == '__main__':
    # 本地运行用 5000，云端会自动指定 PORT 环境变量
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
