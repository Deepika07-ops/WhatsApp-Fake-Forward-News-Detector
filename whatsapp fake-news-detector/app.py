import streamlit as st
import anthropic

st.set_page_config(page_title="WhatsApp Fake News Detector", page_icon="🔍")

st.title("🔍 WhatsApp Forward Checker")
st.write("Paste any WhatsApp forward and instantly find out if it's real or fake!")

api_key = st.text_input("Enter your Claude API Key", type="password")

forward_text = st.text_area("Paste the WhatsApp forward message here:", height=150)

if st.button("Check This Forward 🔍"):
    if not api_key:
        st.error("Please enter your API key first!")
    elif not forward_text:
        st.warning("Please paste a WhatsApp forward message!")
    else:
        with st.spinner("AI is analyzing this forward..."):
            client = anthropic.Anthropic(api_key=api_key)

            message = client.messages.create(
                model="claude-sonnet-4-6",
                max_tokens=1024,
                messages=[
                    {
                        "role": "user",
                        "content": f"""You are a WhatsApp forward fact-checker for Indian users.

Analyze this WhatsApp forward message and give:
1. VERDICT: Fake / Real / Misleading / Uncertain
2. TRUST SCORE: 0-100 (0 = definitely real, 100 = definitely fake)
3. EXPLANATION: 2-3 sentences explaining why
4. RED FLAGS: List 3 specific red flags (or say None if real)
5. WHATSAPP REPLY: A short polite message to send back in the group

WhatsApp Forward:
{forward_text}

Format your response exactly like this:
VERDICT: [your verdict]
TRUST SCORE: [number]/100
EXPLANATION: [your explanation]
RED FLAGS: [flag1] | [flag2] | [flag3]
WHATSAPP REPLY: [reply message]"""
                    }
                ]
            )

            response = message.content[0].text
            lines = response.strip().split('\n')

            result = {}
            for line in lines:
                if ':' in line:
                    key, value = line.split(':', 1)
                    result[key.strip()] = value.strip()

            verdict = result.get('VERDICT', 'Uncertain')
            score = result.get('TRUST SCORE', '50/100')
            explanation = result.get('EXPLANATION', '')
            red_flags = result.get('RED FLAGS', 'None')
            reply = result.get('WHATSAPP REPLY', '')

            if 'Fake' in verdict:
                st.error(f"🚨 VERDICT: {verdict}")
            elif 'Real' in verdict:
                st.success(f"✅ VERDICT: {verdict}")
            elif 'Misleading' in verdict:
                st.warning(f"⚠️ VERDICT: {verdict}")
            else:
                st.info(f"🤔 VERDICT: {verdict}")

            st.metric("Fake Score", score)

            st.subheader("📋 Why?")
            st.write(explanation)

            st.subheader("🚩 Red Flags")
            if red_flags != 'None':
                flags = red_flags.split('|')
                for flag in flags:
                    st.write(f"• {flag.strip()}")
            else:
                st.write("✅ No red flags found!")

            st.subheader("💬 Send This Reply in Your Group")
            st.code(reply, language=None)

st.markdown("---")
st.caption("Built with Claude AI | For educational purposes only")