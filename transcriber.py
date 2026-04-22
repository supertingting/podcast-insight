"""语音转文字模块 - 阿里云 DashScope Whisper"""
import os
import dashscope
from dashscope import Audio
from config import DASHSCOPE_API_KEY, TRANSCRIPTION_MODEL


def transcribe_audio(audio_file_path: str) -> str:
    """使用阿里云 Whisper 转写音频"""
    
    if not DASHSCOPE_API_KEY:
        raise ValueError("DASHSCOPE_API_KEY 未设置")
    
    dashscope.api_key = DASHSCOPE_API_KEY
    
    # 使用阿里云 Paraformer 语音识别
    # 注意：dashscope 的 Audio API 可能需要根据实际文档调整
    
    try:
        # 方案1: 使用文件转写 API
        response = Audio.transcription(
            model=TRANSCRIPTION_MODEL,
            file_urls=[f"file://{os.path.abspath(audio_file_path)}"]
        )
        
        if response.status_code == 200:
            # 获取转写结果（可能需要轮询）
            task_id = response.output['task_id']
            print(f"转写任务已提交: {task_id}")
            
            # 轮询获取结果
            return wait_for_transcription(task_id)
        else:
            print(f"转写失败: {response.code} - {response.message}")
            return None
            
    except Exception as e:
        print(f"转写出错: {e}")
        return None


def wait_for_transcription(task_id: str, max_wait: int = 300) -> str:
    """轮询等待转写完成"""
    import time
    
    waited = 0
    while waited < max_wait:
        try:
            response = Audio.transcription_result(task_id=task_id)
            
            if response.status_code == 200:
                status = response.output['task_status']
                print(f"转写状态: {status}")
                
                if status == 'SUCCEEDED':
                    # 获取转写文本
                    transcription = response.output['results'][0]['transcription_text']
                    return transcription
                elif status == 'FAILED':
                    print(f"转写失败: {response.output.get('message', 'Unknown error')}")
                    return None
            
            time.sleep(5)
            waited += 5
            
        except Exception as e:
            print(f"查询转写状态出错: {e}")
            time.sleep(5)
            waited += 5
    
    return None


# 备选方案: 使用 OpenAI Whisper API（如果阿里云不可用）
def transcribe_with_openai(audio_file_path: str, openai_api_key: str = None) -> str:
    """使用 OpenAI Whisper 转写（备选方案）"""
    from openai import OpenAI
    
    if not openai_api_key:
        raise ValueError("OpenAI API Key 未设置")
    
    client = OpenAI(api_key=openai_api_key)
    
    with open(audio_file_path, "rb") as audio_file:
        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=audio_file,
            response_format="text"
        )
    
    return transcript


if __name__ == "__main__":
    # 测试（需要实际音频文件）
    print("转写模块测试")
