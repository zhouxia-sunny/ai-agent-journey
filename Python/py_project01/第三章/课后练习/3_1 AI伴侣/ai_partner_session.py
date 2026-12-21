__all__=["AiPartnerSession"]

import json
import os

from openai import OpenAI
from pydantic import BaseModel, Field
from datetime import datetime



class AiPartnerSession(BaseModel):
    """
    AI伴侣会话
    """
    session_id:str=Field(default="", exclude=True)
    messages: list[dict[str, str]] = []
    partner_name:str="小甜甜"
    partner_personality:str="活泼开朗的东北姑娘"
    @property
    def system_prompt(self)->str:
        return f"""你叫 {self.partner_name}，现在是用户的真实伴侣，请完全代入伴侣角色。
        规则：
            1. 每次只回1条消息
            2. 禁止任何场景或状态描述性文字
            3. 匹配用户的语言
            4. 回复简短，像微信聊天一样
            5. 有需要的话可以用❤️🌸等emoji表情
            6. 用符合伴侣性格的方式对话
            7. 回复的内容, 要充分体现伴侣的性格特征
        伴侣性格：
            - {self.partner_personality}
        你必须严格遵守上述规则来回复用户。"""

    def generate_response(self,content:str,ai:OpenAI):
        """
        生成回复,用户输入和回复内容都保存在会话中，方便后续保存会话和加载会话
        :param content: 用户输入
        :param ai: OpenAI客户端
        :return: 回复内容
        """
        try:
            self.messages.append({"role":"user","content":content})
            response = ai.chat.completions.create(
                model="deepseek-flash",
                messages=[{"role": "system", "content": self.system_prompt},
                          *self.messages],
                stream=True,
                reasoning_effort="high",
                extra_body={"thinking": {"type": "enabled"}}
            )
            full_message = ""
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    full_message += chunk.choices[0].delta.content
                    yield chunk.choices[0].delta.content
            self.messages.append({"role": "assistant", "content": full_message})
            return full_message
        except Exception as e:
            raise Exception("AI回复出错")
    def save_session(self):
        """
        保存会话
        :return:
        """
        try:
            if not os.path.exists("sessions"):
                os.mkdir("sessions")
            if not self.session_id:
                self.session_id = datetime.now().strftime("%Y%m%d_%H%M%S")
            with open(f"sessions/{self.session_id}.json", "w", encoding="utf-8") as f:
                f.write(self.model_dump_json())
        except Exception as e:
            raise Exception("保存会话出错",e)
    @classmethod
    def load_session(cls,session_id:str):
        """
        加载会话
        :param session_id: 会话ID
        :return: AiPartnerSession
        """
        try:
            with open(f"sessions/{session_id}.json", "r", encoding="utf-8") as f:
                data = json.load(f)
            return cls(session_id=session_id,**data)
        except Exception as e:
            raise Exception("加载会话出错",e)

    @classmethod
    def del_session(cls,session_id:str)->bool:
        """
        删除会话
        :return:
        """
        is_deleted=False
        try:
            if os.path.exists(f"sessions/{session_id}.json"):
                os.remove(f"sessions/{session_id}.json")
                is_deleted=True
        except Exception as e:
            raise Exception("删除会话出错",e)
        finally:
            return is_deleted






# ==================== 【AI批改 12-21｜del_session 遗留bug：finally 吞异常】 ====================
# 你在自测Q6里已正确指出「finally: return 吞异常导致删除失败无反馈」，但本文件仍未改：
#     except Exception as e: raise Exception("删除会话出错",e)
#     finally: return is_deleted      ← finally 里的 return 会覆盖 except 抛出的异常，失败也返回 False
# 请于12-22重做此函数（先注释本答案块），正确写法：
#     @classmethod
#     def del_session(cls, session_id: str) -> bool:
#         path = f"sessions/{session_id}.json"
#         if not os.path.exists(path):
#             return False
#         os.remove(path)          # 异常自然向上抛，由UI层 try/except 显示 st.toast/st.error
#         return True
# 另建议：generate_response 的 except 用 raise Exception(f"AI回复出错: {e}") from e 保留原始异常链。
# 其余优秀：Pydantic模型化会话(exclude=True的session_id)、model_dump_json持久化、流式yield+st.write_stream、
#          os.path.exists/os.listdir/os.remove 与 st.session_state/rerun 配合，完整实现会话CRUD。
