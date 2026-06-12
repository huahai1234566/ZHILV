import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'feiyi.db')

def get_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS feiyi_projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            level TEXT,
            description TEXT,
            history TEXT,
            technique TEXT,
            value TEXT,
            region TEXT,
            icon TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inheritors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            project_id INTEGER,
            level TEXT,
            years INTEGER,
            intro TEXT,
            works TEXT,
            awards TEXT,
            photo TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES feiyi_projects(id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS experiences (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            project_id INTEGER,
            type TEXT,
            price REAL,
            duration TEXT,
            description TEXT,
            content TEXT,
            max_people INTEGER,
            address TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES feiyi_projects(id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            project_id INTEGER,
            category TEXT,
            price REAL,
            description TEXT,
            stock INTEGER,
            sales INTEGER DEFAULT 0,
            image TEXT,
            blockchain_hash TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES feiyi_projects(id)
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS knowledge_base (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            question TEXT NOT NULL,
            answer TEXT NOT NULL,
            category TEXT,
            keywords TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_no TEXT UNIQUE NOT NULL,
            user_id INTEGER DEFAULT 1,
            type TEXT NOT NULL,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            status TEXT DEFAULT 'pending',
            icon TEXT,
            quantity INTEGER DEFAULT 1,
            address TEXT,
            phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS workshops (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            project_id INTEGER,
            address TEXT,
            intro TEXT,
            facilities TEXT,
            open_time TEXT,
            phone TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (project_id) REFERENCES feiyi_projects(id)
        )
    ''')
    
    conn.commit()
    
    cursor.execute("SELECT COUNT(*) FROM feiyi_projects")
    if cursor.fetchone()[0] == 0:
        seed_data(conn)
    
    conn.close()
    print("Database initialized successfully!")

def seed_data(conn):
    cursor = conn.cursor()
    
    projects = [
        ('临沭柳编', '传统手工艺', '省级非遗', 
         '临沭柳编是山东省临沂市临沭县的传统手工艺，起源于明代，已有500多年历史。柳编产品以杞柳为原料，编织成各种生活用品和工艺品。',
         '临沭柳编起源于明代洪武年间，当时山西移民将柳编技艺带入临沭。经过数百年的发展，形成了独特的编织技法和艺术风格。2008年被列入山东省非物质文化遗产名录。',
         '主要技法包括平编、立编、穿编、拧编等。编织过程需要经过选料、浸泡、剥皮、晾晒、编织、整形等多道工序。产品种类繁多，包括篮子、筐、篓、家具等。',
         '临沭柳编不仅具有实用价值，还承载着丰富的文化内涵。它体现了劳动人民的智慧和创造力，是传统农耕文化的重要组成部分。柳编产业的发展带动了当地经济增长，为农民增收提供了重要途径。',
         '山东省临沂市临沭县', '🎋'),
        
        ('临沭虎头帽', '民俗文化', '省级非遗',
         '虎头帽是临沭地区传统的儿童服饰，以虎头为造型，寓意虎虎生威、健康成长。是当地重要的民俗文化遗产。',
         '虎头帽的历史可以追溯到明清时期，当地民间认为老虎是百兽之王，能够驱邪避害。因此，为婴幼儿制作虎头帽成为一种传统习俗，寄托着长辈对孩子的美好祝愿。',
         '虎头帽的制作需要经过设计、剪裁、刺绣、缝制等多道工序。主要技法包括平绣、盘金绣、打籽绣等。帽子的虎头造型生动，眼睛、鼻子、嘴巴等部位都经过精心设计。',
         '虎头帽承载着丰富的民俗文化内涵，体现了民间对儿童的关爱和对美好生活的向往。它是传统手工艺与民俗文化的完美结合，具有重要的文化传承价值。',
         '山东省临沂市临沭县', '🎀'),
        
        ('临沭剪纸', '传统美术', '市级非遗',
         '临沭剪纸是当地传统的民间艺术，以剪刀或刻刀为工具，在纸上剪刻出各种图案，具有浓郁的地方特色。',
         '临沭剪纸历史悠久，是当地民间重要的装饰艺术。每逢春节、婚嫁等喜庆场合，人们都会用剪纸装饰门窗，增添喜庆气氛。',
         '剪纸技法主要包括阳剪、阴剪、混合剪等。题材广泛，包括花鸟鱼虫、人物故事、吉祥图案等。作品线条流畅，造型生动。',
         '临沭剪纸是民间艺术的重要组成部分，反映了当地人民的生活习俗和审美情趣。它具有重要的艺术价值和民俗研究价值。',
         '山东省临沂市临沭县', '✂️'),
         
        ('临沭面塑', '传统技艺', '市级非遗',
         '临沭面塑是一种传统的民间手工艺，以面粉为主要原料，捏塑成各种人物、动物和花卉造型。',
         '面塑艺术在临沭地区流传已久，最初用于祭祀和节庆活动。后来逐渐发展成为一种独立的民间艺术形式。',
         '面塑制作需要经过和面、调色、捏塑、蒸制等工序。技法包括捏、搓、揉、掀、点等。作品色彩鲜艳，形象生动。',
         '面塑是民间传统技艺的重要组成部分，体现了劳动人民的创造力和艺术才能。它具有重要的艺术价值和民俗文化价值。',
         '山东省临沂市临沭县', '🥟')
    ]
    
    cursor.executemany('''
        INSERT INTO feiyi_projects (name, category, level, description, history, technique, value, region, icon)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', projects)
    
    inheritors = [
        ('杨进邦', 1, '省级传承人', 45, 
         '杨进邦，临沭柳编省级代表性传承人，从事柳编技艺40余年。他精通各种编织技法，作品多次获得国家级奖项。',
         '《柳编大花篮》《柳编家具系列》《柳编艺术品》等',
         '山东省民间艺术大师、山东省工艺美术大师、国家级非遗传承人',
         '👨‍🎨'),
        ('王秀英', 2, '市级传承人', 35,
         '王秀英，临沭虎头帽市级传承人，自幼跟随母亲学习刺绣技艺。她的虎头帽作品工艺精湛，深受当地群众喜爱。',
         '《传统虎头帽》《儿童虎头鞋》《虎头枕》等',
         '临沂市非遗传承人、临沭县民间艺术家',
         '👩‍🎨'),
        ('张明华', 3, '市级传承人', 30,
         '张明华，临沭剪纸市级传承人，作品风格独特，融合了传统与现代元素。',
         '《百鸟朝凤》《十二生肖》《福禄寿喜》等',
         '临沂市非遗传承人',
         '👴')
    ]
    
    cursor.executemany('''
        INSERT INTO inheritors (name, project_id, level, years, intro, works, awards, photo)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    ''', inheritors)
    
    experiences = [
        ('柳编研学体验', 1, '研学', 298, '3小时', 
         '深入了解柳编文化，亲手体验编织乐趣，带走自己的作品',
         '参观柳编展览、学习编织技法、制作柳编小物件、获得研学证书',
         20, '临沭县柳编艺术馆'),
        ('亲子柳编手作', 1, '亲子', 198, '2小时',
         '亲子互动体验，培养孩子动手能力，感受传统文化魅力',
         '亲子互动教学、制作简单柳编作品、合影留念',
         10, '临沭县非遗体验中心'),
        ('虎头帽制作体验', 2, '手作', 168, '2小时',
         '学习虎头帽制作技艺，了解民俗文化内涵',
         '学习刺绣基础、制作虎头帽小饰品、了解虎头帽文化',
         15, '临沭县民俗文化馆'),
        ('非遗美食一日游', 1, '美食', 398, '全天',
         '品尝当地非遗美食，体验传统制作工艺',
         '参观传统酿造作坊、体验面食制作、品尝特色美食',
         30, '临沭县非遗美食街')
    ]
    
    cursor.executemany('''
        INSERT INTO experiences (name, project_id, type, price, duration, description, content, max_people, address)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', experiences)
    
    products = [
        ('柳编收纳篮', 1, '家居', 68, '手工编织收纳篮，环保实用', 100, 256, '/static/images/banner6.png', 'BC001'),
        ('柳编果盘', 1, '家居', 48, '精致柳编果盘，自然美观', 150, 189, '/static/images/banner6.png', 'BC002'),
        ('虎头帽', 2, '服饰', 128, '传统手工虎头帽，寓意吉祥', 50, 89, '🎀', 'BC003'),
        ('虎头鞋', 2, '服饰', 88, '手工虎头鞋，舒适可爱', 80, 156, '👟', 'BC004'),
        ('柳编艺术摆件', 1, '艺术', 188, '艺术级柳编摆件，收藏佳品', 30, 45, '/static/images/banner6.png', 'BC005'),
        ('剪纸套装', 3, '文创', 38, '剪纸体验套装，含教程', 200, 320, '✂️', 'BC006')
    ]
    
    cursor.executemany('''
        INSERT INTO products (name, project_id, category, price, description, stock, sales, image, blockchain_hash)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', products)
    
    knowledge = [
        ('什么是临沭柳编？', '临沭柳编是山东省临沂市临沭县的传统手工艺，起源于明代，已有500多年历史。以杞柳为原料，编织成各种生活用品和工艺品，2008年被列入山东省非物质文化遗产名录。', '非遗介绍', '柳编,临沭,传统手工艺'),
        ('柳编的主要技法有哪些？', '柳编的主要技法包括平编、立编、穿编、拧编等。编织过程需要经过选料、浸泡、剥皮、晾晒、编织、整形等多道工序。', '技艺介绍', '技法,编织,工艺'),
        ('虎头帽有什么寓意？', '虎头帽寓意虎虎生威、健康成长。民间认为老虎是百兽之王，能够驱邪避害，为孩子戴上虎头帽寄托着长辈的美好祝愿。', '民俗文化', '虎头帽,寓意,民俗'),
        ('如何预约非遗体验？', '您可以通过智旅非遗小程序的"体验预约"功能，选择感兴趣的项目进行预约。支持研学、亲子、手作等多种体验类型。', '预约指南', '预约,体验,报名'),
        ('区块链分账是如何运作的？', '消费即确权，系统自动将收益按比例分配：手艺人60%、传承基金15%、平台运营15%、工坊运维10%。所有记录上链存证，公开透明。', '区块链', '分账,区块链,收益'),
        ('什么是1+3工坊模式？', '1+3工坊模式是指1个核心非遗工坊，联动文创市集、研学基地、主题民宿3种业态，形成可复制、可定制的非遗体验生态。', '工坊介绍', '工坊,1+3,业态'),
        ('AI助手能做什么？', 'AI助手可以回答非遗相关问题、推荐体验项目、讲解技艺知识、提供路线规划等服务。支持文字和语音交互，是您的智能非遗导游。', 'AI功能', 'AI,助手,智能'),
        ('如何购买非遗文创产品？', '您可以在文创商城浏览和购买非遗文创产品。所有产品都有区块链溯源码，扫码可验真，消费自动分账给传承人。', '购物指南', '购买,文创,商城'),
        ('传承基金有什么作用？', '传承基金用于技艺培训、数字化保护、新人孵化等。每笔消费的15%自动注入基金，取之于非遗，用之于非遗。', '基金介绍', '基金,传承,保护'),
        ('临沭有哪些非遗项目？', '临沭主要有临沭柳编、临沭虎头帽、临沭剪纸、临沭面塑等非遗项目。其中柳编和虎头帽为省级非遗项目。', '非遗列表', '临沭,非遗,项目')
    ]
    
    cursor.executemany('''
        INSERT INTO knowledge_base (question, answer, category, keywords)
        VALUES (?, ?, ?, ?)
    ''', knowledge)
    
    workshops = [
        ('临沭柳编艺术馆', 1, '临沭县城关镇', 
         '集柳编展示、体验、销售于一体的综合性场馆',
         '展示厅、体验区、销售区、休息区',
         '周一至周日 9:00-17:00',
         '0539-XXXXXXX'),
        ('临沭非遗体验中心', 1, '临沭县文化广场',
         '综合性非遗体验场馆，可体验多种非遗项目',
         '柳编体验室、虎头帽工作室、剪纸教室、面塑工坊',
         '周一至周日 8:30-18:00',
         '0539-XXXXXXX')
    ]
    
    cursor.executemany('''
        INSERT INTO workshops (name, project_id, address, intro, facilities, open_time, phone)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', workshops)
    
    orders = [
        ('ORD20240508001', 1, 'experience', '柳编研学体验', '体验预约 | 2024-05-08', 298, 'done', '🎋', 1, '临沭县柳编艺术馆', '138****8888'),
        ('ORD20240510002', 1, 'mall', '虎头帽刺绣挂件', '文创购买 | 2024-05-10', 128, 'pending', '🎀', 1, '山东省临沂市临沭县', '138****8888'),
        ('ORD20240515003', 1, 'experience', '非遗研学营（亲子）', '体验预约 | 2024-05-20', 396, 'pending', '📚', 2, '临沭县非遗体验中心', '138****8888'),
        ('ORD20240512004', 1, 'service', '非遗技艺摄影服务', '服务订单 | 2024-05-12', 588, 'done', '📸', 1, '临沭县文化广场', '138****8888'),
        ('ORD20240518005', 1, 'mall', '柳编艺术摆件', '文创购买 | 2024-05-18', 188, 'paid', '🎨', 1, '山东省临沂市临沭县', '138****8888'),
        ('ORD20240520006', 1, 'experience', '虎头帽制作体验', '体验预约 | 2024-05-20', 168, 'pending', '🎀', 1, '临沭县民俗文化馆', '138****8888'),
        ('ORD20240522007', 1, 'service', '非遗活动策划', '服务订单 | 2024-05-22', 2980, 'pending', '📋', 1, '临沭县文旅局', '138****8888')
    ]
    
    cursor.executemany('''
        INSERT INTO orders (order_no, user_id, type, name, description, price, status, icon, quantity, address, phone)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', orders)
    
    conn.commit()
    print("Seed data inserted successfully!")

if __name__ == '__main__':
    init_db()
