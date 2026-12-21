import torch

probs = torch.softmax(outputs.logits, dim=-1)[0].tolist()
labels = [model.config.id2label[i] for i in range(len(probs))]

best = max(range(len(probs)), key=probs.__getitem__)
st.subheader(f"Hasil: {labels[best]}")

for label, p in zip(labels, probs):
    st.write(f"{label}: {p:.1%}")
    st.progress(p)