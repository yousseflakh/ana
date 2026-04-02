import streamlit as st
import random
import time

# --- إعدادات الصفحة والتصميم (نفس ألوان Tkinter ديالك) ---
st.set_page_config(page_title="Quiz: Le mur de glace", layout="centered")

st.markdown("""
    <style>
    .stApp { background-color: #2c3e50; color: white; }
    /* أزرار الأجوبة */
    div.stButton > button { 
        background-color: #34495e; color: white; border-radius: 5px; 
        height: 3em; width: 100%; font-size: 18px; border: none;
    }
    /* زر إضافة سؤال */
    .add-btn button { background-color: #f39c12 !important; color: white !important; font-weight: bold; }
    /* زر التالي */
    .next-btn button { background-color: #3498db !important; color: white !important; font-weight: bold; }
    
    .question-text { font-size: 24px; font-weight: bold; text-align: center; padding: 20px; }
    .score-text { color: #f1c40f; font-size: 20px; text-align: center; font-weight: bold; }
    </style>
    """, unsafe_allow_html=True)

# --- تهيئة الحالة (Session State) للحفاظ على البيانات ---
if 'questions' not in st.session_state:
    st.session_state.questions = [{"question": "Où se situe l’Antarctique ?", "options": ["Nord", "Centre", "Sud", "L'est"], "answer": "Sud"}]
st.session_state.questions = [{"question": "Pensez-vous qu'il y ait quelque chose au-delà du mur de glace ?", "options": ["il nya rien", "la fin de la terre"], "answer": "Des êtres vivants très étrange"}
if 'score' not in st.session_state: st.session_state.score = 0
if 'current_idx' not in st.session_state: st.session_state.current_idx = 0
if 'attempts_in_current' not in st.session_state: st.session_state.attempts_in_current = 0
if 'answered_correctly' not in st.session_state: st.session_state.answered_correctly = False
if 'wrong_options' not in st.session_state: st.session_state.wrong_options = []

# --- 1. زر إضافة سؤال (Ajouter une Question) ---
with st.expander("➕ Ajouter une Question"):
    with st.form("add_q_form", clear_on_submit=True):
        new_q = st.text_input("La question :")
        ans = st.text_input("Réponse correcte :")
        o2 = st.text_input("Fausse option 1 :")
        o3 = st.text_input("Fausse option 2 :")
        o4 = st.text_input("Fausse option 3 :")
        if st.form_submit_button("Ajouter"):
            if all([new_q, ans, o2, o3, o4]):
                st.session_state.questions.append({"question": new_q, "options": [ans, o2, o3, o4], "answer": ans})
                st.success("Question ajoutée avec succès !")

# --- 2. عرض السؤال الحالي ---
if st.session_state.current_idx < len(st.session_state.questions):
    idx = st.session_state.current_idx
    q_data = st.session_state.questions[idx]
    
    st.markdown(f'<p class="question-text">Question {idx + 1}: {q_data["question"]}</p>', unsafe_allow_html=True)

    # خلط الخيارات وتثبيتها
    if f"shuffle_{idx}" not in st.session_state:
        opts = list(q_data["options"])
        random.shuffle(opts)
        st.session_state[f"shuffle_{idx}"] = opts
    
    options = st.session_state[f"shuffle_{idx}"]

    # --- 3. عرض الأزرار ومنطق الإجابة (Suspense) ---
    cols = st.columns(1) # وضع الأزرار تحت بعضها
    for option in options:
        # إذا كانت الإجابة خاطئة سابقا، نظهرها بالأحمر (بمحاكاة النص)
        btn_label = f"✖ {option}" if option in st.session_state.wrong_options else option
        
        # تعطيل الزر إذا جاوب صح أو إذا كان الزر هو اللي خطأ فيه
        is_disabled = st.session_state.answered_correctly or option in st.session_state.wrong_options

        if st.button(btn_label, key=f"btn_{idx}_{option}", disabled=is_disabled):
            # محاكاة التشويق (اللون البرتقالي في Tkinter)
            with st.spinner('Vérification...'):
                time.sleep(0.5) # وقت قصير للتشويق
                
                if option == q_data["answer"]:
                    st.session_state.answered_correctly = True
                    # نزيد السكور فقط إذا أصاب من المرة الأولى في هذا السؤال
                    if st.session_state.attempts_in_current == 0:
                        st.session_state.score += 1
                    st.rerun()
                else:
                    st.session_state.attempts_in_current += 1
                    st.session_state.wrong_options.append(option)
                    st.rerun()

    # --- 4. إظهار النتيجة وزر Suivant ---
    if st.session_state.answered_correctly:
        st.success(f"✅ Correct ! La réponse est : {q_data['answer']}")
        if st.button("Suivant ➔", key="next_btn"):
            st.session_state.current_idx += 1
            st.session_state.attempts_in_current = 0
            st.session_state.answered_correctly = False
            st.session_state.wrong_options = []
            st.rerun()

else:
    # شاشة النهاية (Score Final)
    st.balloons()
    st.markdown(f"<h2 style='text-align: center;'>Fin du Quiz !</h2>", unsafe_allow_html=True)
    st.markdown(f"<h3 style='text-align: center;'>Score final: {st.session_state.score}/{len(st.session_state.questions)}</h3>", unsafe_allow_html=True)
    if st.button("Recommencer"):
        st.session_state.current_idx = 0
        st.session_state.score = 0
        st.session_state.attempts_in_current = 0
        st.session_state.answered_correctly = False
        st.session_state.wrong_options = []
        st.rerun()

# --- 5. السكور في الأسفل ---
st.markdown("---")
st.markdown(f'<p class="score-text">Score: {st.session_state.score}</p>', unsafe_allow_html=True)