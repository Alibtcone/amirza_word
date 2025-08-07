import streamlit as st
import itertools


# بارگذاری واژه‌های معتبر فارسی
def load_words():
    with open("C:/Users/Diba/Desktop/new/words.txt", "r", encoding="utf-8") as f:
        words = set(word.strip() for word in f.readlines())
    return words


dictionary = load_words()

# رابط کاربری
st.title("🧠 ترکیب‌ساز واژگان فارسی معنادار")
st.write("با وارد کردن چند حرف فارسی، کلمات واقعی از واژه‌نامه استخراج می‌شوند.")

letters_input = st.text_input("🔤 حروف را با فاصله وارد کن (مثلاً: س ل ا م):")

if letters_input:
    letters = letters_input.strip().split()
    if len(set(letters)) < 2:
        st.warning("حداقل دو حرف یکتا وارد کن.")
    else:
        found_words = set()
        length_counts = {i: 0 for i in range(2, 8)}

        st.write("✅ کلمات معنادار پیدا شده:")
        for length in range(2, 8):
            if length > len(letters):
                continue
            for p in itertools.permutations(letters, length):
                word = ''.join(p)
                if word in dictionary and word not in found_words:
                    found_words.add(word)
                    st.write(word)
                    length_counts[length] += 1

        # نمایش آمار
        st.markdown("---")
        st.subheader("📊 آمار کلمات پیدا شده:")
        for length in range(2, 8):
            count = length_counts[length]
            if count > 0:
                st.write(f"{length} حرفی: {count} کلمه")
        st.success(f"مجموع: {len(found_words)} کلمه معنادار")