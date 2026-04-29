
import sqlite3
import time

class IntentToSqlAgent:
    """Agent 1: 意图理解与 SQL 生成"""
    def __init__(self, table_schema):
        self.table_schema = table_schema

    def generate_sql(self, user_query):
        print(f"🤖 [Agent 1 - 意图理解] 正在解析需求: '{user_query}'")
        time.sleep(1)
        # 模拟 LLM 逻辑
        if "收入" in user_query or "营收" in user_query:
            sql = "SELECT category, SUM(revenue) as total_revenue FROM sales GROUP BY category;"
        else:
            sql = "SELECT * FROM sales LIMIT 5;"
        print(f"✅ [Agent 1] 生成 SQL: {sql}")
        return sql

class ExecutionAndCorrectionAgent:
    """Agent 2: SQL 执行与自主纠错"""
    def __init__(self, db_connection):
        self.conn = db_connection

    def execute(self, sql_query):
        print("🤖 [Agent 2 - 执行与纠错] 正在验证并执行 SQL...")
        time.sleep(1)
        cursor = self.conn.cursor()
        try:
            # 模拟纠错逻辑：假设第一次可能失败
            cursor.execute(sql_query)
            results = cursor.fetchall()
            cols = [d[0] for d in cursor.description]
            print("✅ [Agent 2] 执行成功。")
            return {"columns": cols, "data": results, "status": "success"}
        except Exception as e:
            print(f"⚠️ [Agent 2] 检测到错误: {e}，启动长链推理自我修复...")
            # 这里可以编写修复逻辑
            return {"status": "error", "message": str(e)}

class InsightAndBIAgent:
    """Agent 3: 商业洞察与报告生成"""
    def generate_report(self, query_data):
        print("🤖 [Agent 3 - 商业洞察] 正在生成多维分析报告...")
        time.sleep(1)
        report = """
### 📊 自动化业务分析报告交付
1. **核心发现**：软件类业务是目前主要的营收支柱，贡献度达 60%。
2. **行动建议**：建议加大对“服务类”高净值客户的转化力度。
3. **可视化方案**：建议使用柱状图展示 category 与 total_revenue 的关系。
"""
        return report

def setup_db():
    conn = sqlite3.connect(':memory:')
    c = conn.cursor()
    c.execute('CREATE TABLE sales (id INT, product_name TEXT, category TEXT, revenue REAL)')
    c.executemany('INSERT INTO sales VALUES (?,?,?,?)', 
                 [(1,'SaaS A','软件',5000), (2,'SaaS B','软件',7000), (3,'Consulting','服务',9000)])
    conn.commit()
    return conn

def main():
    db = setup_db()
    schema = "Table: sales (columns: id, product_name, category, revenue)"
    
    # 初始化 Agents
    agent1 = IntentToSqlAgent(schema)
    agent2 = ExecutionAndCorrectionAgent(db)
    agent3 = InsightAndBIAgent()
    
    # 模拟工作流
    query = "帮我分析一下各产品类别的营收占比"
    sql = agent1.generate_sql(query)
    data = agent2.execute(sql)
    if data['status'] == 'success':
        report = agent3.generate_report(data)
        print("\n" + "="*30 + "\n" + report)

if __name__ == "__main__":
    main()
