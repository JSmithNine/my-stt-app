import streamlit as st
from openai import OpenAI
import os

# Web App Interface
st.set_page_config(page_title="Burmese Speech to Text", page_icon="🎙️")
st.title("🎙️ မြန်မာစကားပြောမှ စာသားပြောင်းစနစ်")
st.write("iPhone ကနေ အသံဖိုင် (mp3, m4a, wav) တင်ပြီး မြန်မာစာပြောင်းနိုင်ပါတယ်။")

# OpenAI API Key ထည့်ရန်
api_key = st.text_input("OpenAI API Key ကို ထည့်ပါ", type="password")

if api_key:
    client = OpenAI(api_key=api_key)
    
    # အသံဖိုင် တင်ရန်
    uploaded_file = st.file_uploader("အသံဖိုင် ရွေးချယ်ပါ", type=["mp3", "m4a", "wav", "webm"])

    if uploaded_file is not None:
        st.audio(uploaded_file, format='audio/wav')
        
        if st.button("စာသားအဖြစ် ပြောင်းမည်"):
            with st.spinner("ခဏစောင့်ပါ... မြန်မာစာ ပြောင်းနေပါတယ်..."):
                try:
                    # ယာယီဖိုင်အဖြစ် သိမ်းဆည်းခြင်း
                    with open("temp_audio.mp3", "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    
                    # Whisper API ကို အသုံးပြုခြင်း
                    audio_file = open("temp_audio.mp3", "rb")
                    transcript = client.audio.transcriptions.create(
                        model="whisper-1", 
                        file=audio_file,
                        language="my"  # မြန်မာဘာသာစကား သတ်မှတ်ချက်
                    )
                    
                    # ရလဒ်ကို ပြသခြင်း
                    st.success("ပြောင်းလဲမှု အောင်မြင်ပါသည်!")
                    st.text_area("ရရှိလာသည့် မြန်မာစာသားများ -", value=transcript.text, height=300)
                    
                    # ယာယီဖိုင်ကို ပြန်ဖျက်ခြင်း
                    audio_file.close()
                    os.remove("temp_audio.mp3")
                    
                except Exception as e:
                    st.error(f"အမှားအယွင်းရှိပါသည်: {e}")
else:
    st.info("ဆက်လက်လုပ်ဆောင်ရန် OpenAI API Key ကို အပေါ်မှာ အရင်ထည့်ပေးပါ။")
