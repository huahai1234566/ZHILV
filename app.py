from flask import Flask, render_template, request, jsonify
import requests
import os
import socket
from dotenv import load_dotenv
from database import init_db, get_db

original_getfqdn = socket.getfqdn
def patched_getfqdn(name=''):
    try:
        return original_getfqdn(name)
    except UnicodeDecodeError:
        return str(name) if name else 'localhost'
socket.getfqdn = patched_getfqdn

load_dotenv()
app = Flask(__name__)

init_db()

def search_local_knowledge(query):
    """Search local knowledge base first for faster response"""
    conn = get_db()
    cursor = conn.cursor()
    
    keywords = query.lower()
    
    cursor.execute('''
        SELECT question, answer, keywords FROM knowledge_base
        WHERE question LIKE ? OR keywords LIKE ?
        ORDER BY id
    ''', (f'%{query}%', f'%{keywords}%'))
    
    results = cursor.fetchall()
    conn.close()
    
    if results:
        return results[0]['answer']
    return None

def get_projects_from_db():
    """Get all feiyi projects from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM feiyi_projects')
    projects = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return projects

def get_experiences_from_db():
    """Get all experiences from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT e.*, p.name as project_name 
        FROM experiences e 
        LEFT JOIN feiyi_projects p ON e.project_id = p.id
    ''')
    experiences = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return experiences

def get_products_from_db():
    """Get all products from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT pr.*, p.name as project_name 
        FROM products pr 
        LEFT JOIN feiyi_projects p ON pr.project_id = p.id
    ''')
    products = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return products

def get_inheritors_from_db():
    """Get all inheritors from database"""
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        SELECT i.*, p.name as project_name 
        FROM inheritors i 
        LEFT JOIN feiyi_projects p ON i.project_id = p.id
    ''')
    inheritors = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return inheritors

def get_orders_from_db(order_type=None):
    """Get orders from database with optional type filter"""
    conn = get_db()
    cursor = conn.cursor()
    
    if order_type and order_type != 'all':
        cursor.execute('SELECT * FROM orders WHERE type = ? ORDER BY created_at DESC', (order_type,))
    else:
        cursor.execute('SELECT * FROM orders ORDER BY created_at DESC')
    
    orders = [dict(row) for row in cursor.fetchall()]
    conn.close()
    return orders

@app.route('/')
def launch():
    return render_template('launch.html')

@app.route('/index.html')
def index():
    return render_template('index.html')

@app.route('/login')
@app.route('/login.html')
def login():
    return render_template('login.html')

@app.route('/map')
@app.route('/map.html')
def map_page():
    return render_template('map.html')

@app.route('/project')
@app.route('/project.html')
def project():
    return render_template('project.html')

@app.route('/project2')
@app.route('/project2.html')
def project2():
    return render_template('project2.html')

@app.route('/experience')
@app.route('/experience.html')
def experience():
    return render_template('experience.html')

@app.route('/mall')
@app.route('/mall.html')
def mall():
    return render_template('mall.html')

@app.route('/profile')
@app.route('/profile.html')
def profile():
    return render_template('profile.html')

@app.route('/orders')
@app.route('/orders.html')
def orders():
    return render_template('orders.html')

@app.route('/favorites')
@app.route('/favorites.html')
def favorites():
    return render_template('favorites.html')

@app.route('/certificates')
@app.route('/certificates.html')
def certificates():
    return render_template('certificates.html')

@app.route('/settings')
@app.route('/settings.html')
def settings():
    return render_template('settings.html')

@app.route('/fund')
@app.route('/fund.html')
def fund():
    return render_template('fund.html')

@app.route('/ai')
@app.route('/ai.html')
def ai():
    return render_template('ai.html')

@app.route('/ar')
@app.route('/ar.html')
def ar():
    return render_template('ar.html')

@app.route('/news')
@app.route('/news.html')
def news():
    return render_template('news.html')

@app.route('/datacenter')
@app.route('/datacenter.html')
def datacenter():
    return render_template('datacenter.html')

@app.route('/workshop')
@app.route('/workshop.html')
def workshop():
    return render_template('workshop.html')

@app.route('/inheritor')
@app.route('/inheritor.html')
def inheritor():
    return render_template('inheritor.html')

@app.route('/master')
@app.route('/master.html')
def master():
    return render_template('master.html')

# API Routes for database access
@app.route('/api/projects', methods=['GET'])
def api_projects():
    projects = get_projects_from_db()
    return jsonify({"code": 0, "data": projects})

@app.route('/api/projects/<int:project_id>', methods=['GET'])
def api_project_detail(project_id):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM feiyi_projects WHERE id = ?', (project_id,))
    project = cursor.fetchone()
    if project:
        return jsonify({"code": 0, "data": dict(project)})
    return jsonify({"code": -1, "message": "Project not found"})

@app.route('/api/experiences', methods=['GET'])
def api_experiences():
    experiences = get_experiences_from_db()
    return jsonify({"code": 0, "data": experiences})

@app.route('/api/products', methods=['GET'])
def api_products():
    products = get_products_from_db()
    return jsonify({"code": 0, "data": products})

@app.route('/api/inheritors', methods=['GET'])
def api_inheritors():
    inheritors = get_inheritors_from_db()
    return jsonify({"code": 0, "data": inheritors})

@app.route('/api/orders', methods=['GET'])
def api_orders():
    order_type = request.args.get('type', 'all')
    orders = get_orders_from_db(order_type)
    return jsonify({"code": 0, "data": orders})

@app.route('/api/orders/<string:order_no>', methods=['GET'])
def api_order_detail(order_no):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM orders WHERE order_no = ?', (order_no,))
    order = cursor.fetchone()
    conn.close()
    if order:
        return jsonify({"code": 0, "data": dict(order)})
    return jsonify({"code": -1, "message": "Order not found"})

@app.route('/api/orders/<string:order_no>/pay', methods=['POST'])
def api_order_pay(order_no):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE orders SET status = "paid", updated_at = CURRENT_TIMESTAMP WHERE order_no = ?', (order_no,))
    conn.commit()
    conn.close()
    return jsonify({"code": 0, "message": "Payment successful"})

@app.route('/api/orders/<string:order_no>/cancel', methods=['POST'])
def api_order_cancel(order_no):
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('UPDATE orders SET status = "cancelled", updated_at = CURRENT_TIMESTAMP WHERE order_no = ?', (order_no,))
    conn.commit()
    conn.close()
    return jsonify({"code": 0, "message": "Order cancelled"})

@app.route('/api/knowledge/search', methods=['POST'])
def api_knowledge_search():
    data = request.get_json()
    query = data.get('query', '')
    result = search_local_knowledge(query)
    if result:
        return jsonify({"code": 0, "data": {"answer": result, "source": "local"}})
    return jsonify({"code": -1, "message": "Not found in local database"})

@app.route('/api/ai/chat', methods=['POST'])
def ai_chat():
    """AI chat endpoint"""
    try:
        data = request.get_json()
        user_message = data.get('message', '')
        
        local_answer = search_local_knowledge(user_message)
        
        if local_answer:
            return jsonify({
                "code": 0, 
                "data": {
                    "reply": local_answer,
                    "source": "local_db",
                    "speed": "instant"
                }
            })
        
        api_key = os.getenv('DOUBAO_API_KEY', 'f0770dde-4d49-4078-a2a3-27441fc770a9')
        
        projects = get_projects_from_db()
        experiences = get_experiences_from_db()
        
        context = "Local database info:\n"
        for p in projects:
            context += f"- {p['name']}: {p['description'][:100]}...\n"
        
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        
        body = {
            "model": "doubao-3.5",
            "messages": [
                {
                    "role": "system", 
                    "content": f"""You are ZhiLvFeiYi AI Assistant, specialized in intangible cultural heritage, Liu Bian (willow weaving), Hu Tou Mao (tiger head hat), and Linshu culture. Be friendly and helpful.

{context}

Answer questions based on this local knowledge when relevant. If asked about local projects, experiences, or products, reference the database info."""
                },
                {"role": "user", "content": user_message}
            ]
        }
        
        api_urls = [
            "https://api.doubao.com/chat/completions",
            "https://ark.cn-beijing.volces.com/api/v3/chat/completions"
        ]
        
        session = requests.Session()
        session.trust_env = False
        
        for url in api_urls:
            try:
                response = session.post(url, headers=headers, json=body, timeout=30)
                response_data = response.json()
                
                if "choices" in response_data and len(response_data["choices"]) > 0:
                    reply = response_data["choices"][0]["message"]["content"]
                    return jsonify({
                        "code": 0, 
                        "data": {
                            "reply": reply,
                            "source": "ai_api",
                            "speed": "normal"
                        }
                    })
            except Exception as e:
                print(f"Failed to connect to {url}: {str(e)}")
                continue
        
        return jsonify({
            "code": -1, 
            "data": {
                "reply": "当前网络环境无法访问AI服务，请检查网络连接。您可以尝试询问本地非遗相关问题。"
            }
        })
            
    except Exception as e:
        print("AI service error:", str(e))
        return jsonify({
            "code": -1, 
            "data": {
                "reply": "AI服务暂时不可用，请稍后再试。您可以尝试询问本地非遗相关问题。"
            }
        })

@app.route('/api/ai/smart-recommend', methods=['POST'])
def ai_smart_recommend():
    """AI smart recommendation based on user preferences"""
    try:
        data = request.get_json()
        user_interests = data.get('interests', [])
        
        experiences = get_experiences_from_db()
        products = get_products_from_db()
        
        recommendations = {
            "experiences": experiences[:3],
            "products": products[:3],
            "message": "Based on your interests, here are our recommendations!"
        }
        
        return jsonify({"code": 0, "data": recommendations})
    except Exception as e:
        return jsonify({"code": -1, "message": str(e)})

@app.route('/api/ai/voice', methods=['POST'])
def ai_voice():
    """Voice input processing endpoint"""
    try:
        data = request.get_json()
        text = data.get('text', '')
        
        local_answer = search_local_knowledge(text)
        
        if local_answer:
            return jsonify({
                "code": 0, 
                "data": {
                    "reply": local_answer,
                    "source": "local_db"
                }
            })
        
        return jsonify({
            "code": 0, 
            "data": {
                "reply": "I received your voice input. Let me help you with that.",
                "original_text": text
            }
        })
    except Exception as e:
        return jsonify({"code": -1, "message": str(e)})

@app.route('/api/stats', methods=['GET'])
def api_stats():
    """Get statistics for dashboard"""
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM feiyi_projects')
    project_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM inheritors')
    inheritor_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM experiences')
    experience_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM products')
    product_count = cursor.fetchone()[0]
    
    cursor.execute('SELECT SUM(sales) FROM products')
    total_sales = cursor.fetchone()[0] or 0
    
    conn.close()
    
    return jsonify({
        "code": 0,
        "data": {
            "projects": project_count,
            "inheritors": inheritor_count,
            "experiences": experience_count,
            "products": product_count,
            "total_sales": total_sales
        }
    })

if __name__ == "__main__":
    print("=" * 60)
    print("[Server] ZhiLvFeiYi LinShu Pilot Service Started")
    print("[Local] http://127.0.0.1:8080")
    print("[LAN]   http://10.21.55.150:5050")
    print("[AI]    Local DB + Cloud API Hybrid Mode")
    print("=" * 60)
    app.run(host="0.0.0.0", port=5050, debug=False, use_reloader=False)
