#!/usr/bin/env python3
"""
MiroFish Skill Helper - 简化与 MiroFish API 的交互
"""

import requests
import json
import sys
import time
from typing import Optional, Dict, Any

BASE_URL = "http://localhost:5001/api"

class MiroFishClient:
    """MiroFish API 客户端"""

    def __init__(self, base_url: str = BASE_URL):
        self.base_url = base_url

    def health_check(self) -> bool:
        """检查服务是否运行"""
        try:
            response = requests.get(f"{self.base_url}/health", timeout=5)
            return response.status_code == 200
        except:
            return False

    def upload_seed_material(self, text: str, graph_name: str) -> Dict[str, Any]:
        """上传种子材料构建图谱"""
        url = f"{self.base_url}/graph/upload"
        data = {
            "text": text,
            "graph_name": graph_name,
            "auto_process": True
        }
        response = requests.post(url, json=data, timeout=60)
        return response.json()

    def start_simulation(self, graph_id: str, rounds: int = 20,
                         prediction_goal: str = "") -> Dict[str, Any]:
        """启动仿真模拟"""
        url = f"{self.base_url}/simulation/start"
        data = {
            "graph_id": graph_id,
            "rounds": rounds,
            "prediction_goal": prediction_goal
        }
        response = requests.post(url, json=data, timeout=30)
        return response.json()

    def get_simulation_status(self, simulation_id: str) -> Dict[str, Any]:
        """获取模拟状态"""
        url = f"{self.base_url}/simulation/status/{simulation_id}"
        response = requests.get(url, timeout=10)
        return response.json()

    def get_entities(self, graph_id: str) -> Dict[str, Any]:
        """获取智能体实体"""
        url = f"{self.base_url}/simulation/entities/{graph_id}"
        response = requests.get(url, timeout=30)
        return response.json()

    def generate_report(self, simulation_id: str,
                        format_type: str = "structured") -> Dict[str, Any]:
        """生成预测报告"""
        url = f"{self.base_url}/report/generate"
        data = {
            "simulation_id": simulation_id,
            "format": format_type
        }
        response = requests.post(url, json=data, timeout=60)
        return response.json()

    def chat_with_agent(self, simulation_id: str, agent_id: str,
                        message: str) -> Dict[str, Any]:
        """与智能体对话"""
        url = f"{self.base_url}/simulation/chat"
        data = {
            "simulation_id": simulation_id,
            "agent_id": agent_id,
            "message": message
        }
        response = requests.post(url, json=data, timeout=30)
        return response.json()


def run_prediction(seed_text: str, goal: str, rounds: int = 20):
    """
    运行完整的预测流程

    Args:
        seed_text: 种子材料文本
        goal: 预测目标描述
        rounds: 模拟轮次
    """
    client = MiroFishClient()

    # 1. 检查服务
    print("🔍 检查 MiroFish 服务状态...")
    if not client.health_check():
        print("❌ MiroFish 服务未运行")
        print("请先启动服务：npm run dev")
        sys.exit(1)
    print("✅ 服务正常运行")

    # 2. 上传材料
    print("\n📤 上传种子材料...")
    graph_result = client.upload_seed_material(seed_text, "Prediction Task")
    if not graph_result.get("success"):
        print(f"❌ 上传失败: {graph_result.get('error')}")
        sys.exit(1)
    graph_id = graph_result["data"]["graph_id"]
    print(f"✅ 图谱构建完成: {graph_id}")

    # 3. 启动模拟
    print(f"\n🚀 启动仿真模拟 ({rounds} 轮)...")
    sim_result = client.start_simulation(graph_id, rounds, goal)
    if not sim_result.get("success"):
        print(f"❌ 启动失败: {sim_result.get('error')}")
        sys.exit(1)
    simulation_id = sim_result["data"]["simulation_id"]
    print(f"✅ 模拟已启动: {simulation_id}")

    # 4. 等待完成
    print("\n⏳ 等待模拟完成...")
    while True:
        status = client.get_simulation_status(simulation_id)
        if status.get("success"):
            state = status["data"]["state"]
            progress = status["data"].get("progress", 0)
            print(f"   进度: {progress:.1f}% | 状态: {state}")

            if state == "completed":
                break
            elif state == "failed":
                print(f"❌ 模拟失败")
                sys.exit(1)

        time.sleep(5)

    # 5. 生成报告
    print("\n📊 生成预测报告...")
    report = client.generate_report(simulation_id, "structured")
    if report.get("success"):
        print("✅ 报告生成完成")
        return report["data"]
    else:
        print(f"⚠️ 报告生成失败: {report.get('error')}")
        return None


if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python mirofish_helper.py <seed_file> <prediction_goal> [rounds]")
        print("Example: python mirofish_helper.py news.txt '预测舆情走向' 30")
        sys.exit(1)

    with open(sys.argv[1], 'r', encoding='utf-8') as f:
        seed_text = f.read()

    goal = sys.argv[2]
    rounds = int(sys.argv[3]) if len(sys.argv) > 3 else 20

    result = run_prediction(seed_text, goal, rounds)
    if result:
        print("\n" + "="*50)
        print("📋 预测结果:")
        print(json.dumps(result, indent=2, ensure_ascii=False))
