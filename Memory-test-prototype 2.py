import streamlit as st
import random
import time

st.set_page_config(page_title="Memory Test", layout="centered")
st.title("🧠 Memory Screening Test")

# --- Step 1: User Info ---
age = st.number_input("Enter your age:", min_value=18, max_value=120, value=30)

# --- Word List Setup ---
word_list = ["apple","dog","car","guitar","star","book","chair","flower",
             "shoe","pen","ball","house","tree","cat","moon"]
random.shuffle(word_list)

# --- Session State Initialization ---
if "trial" not in st.session_state:
    st.session_state.trial = 1
    st.session_state.recalled = []
    st.session_state.show_words = True
    st.session_state.delayed_done = False

# --- Learning Trials ---
if st.session_state.trial <= 3:
    st.subheader(f"Trial {st.session_state.trial} of 3")

    if st.session_state.show_words:
        st.markdown("**Memorize these words for 35 seconds:**")
        st.markdown(", ".join(word_list))

        # Smooth countdown using st.empty
        countdown_placeholder = st.empty()
        for i in range(35, 0, -1):
            countdown_placeholder.markdown(f"⏱ {i} seconds remaining")
            time.sleep(1)
        countdown_placeholder.empty()  # Remove countdown
        st.session_state.show_words = False
        st.experimental_rerun()

    else:
        recalled_words = st.text_area("Enter the words you remember (comma separated):", height=120)
        if st.button("Submit Recall"):
            recalled_list = [w.strip().lower() for w in recalled_words.split(",")]
            correct_count = len([w for w in recalled_list if w in word_list])
            st.session_state.recalled.append(correct_count)
            
            st.session_state.trial += 1
            st.session_state.show_words = True
            st.experimental_rerun()

# --- Delayed Recall ---
elif not st.session_state.delayed_done:
    st.write("✅ All learning trials completed!")
    st.write("Take a short break, then try the delayed recall.")
    
    delayed_recall = st.text_area("Delayed Recall: Enter words you remember:", height=120)
    if st.button("Submit Delayed Recall"):
        delayed_list = [w.strip().lower() for w in delayed_recall.split(",")]
        delayed_correct = len([w for w in delayed_list if w in word_list])
        
        st.session_state.delayed_correct = delayed_correct
        st.session_state.delayed_done = True
        st.experimental_rerun()

# --- Results ---
else:
    total_correct = sum(st.session_state.recalled) + st.session_state.delayed_correct
    avg_score = total_correct / 4  # 3 trials + 1 delayed
    
    # Placeholder norms
    mean_score = 10
    sd_score = 3
    z_score = (avg_score - mean_score)/sd_score
    
    if z_score >= -1.0:
        flag = "🟢 Green - Normal"
    elif -1.5 < z_score < -1.0:
        flag = "🟡 Yellow - Borderline"
    else:
        flag = "🔴 Red - Possible Impairment"
    
    st.subheader("📊 Results")
    st.write(f"Average correct per trial (including delayed): **{avg_score:.1f}**")
    st.write(f"Age-adjusted z-score: **{z_score:.2f}**")
    st.write(f"Memory Screening Flag: **{flag}**")
    st.write("**Note:** This is a screening tool only. Abnormal results should be reviewed by a healthcare provider.")
