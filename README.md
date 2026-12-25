# Learn ML and DL in Hindi | मशीन लर्निंग और डीप लर्निंग हिंदी में

आसान हिंदी में Machine Learning (ML) और Deep Learning (DL) के notes. हर topic में:
- सरल भाषा में समझ, रोज़ की ज़िंदगी के उदाहरण के साथ
- एक छोटा Python example जो आप खुद चला सकें
- आख़िर में 3-4 सवाल, ताकि पता चले कि बात समझ आई

Technical शब्द English में ही रखे हैं (जैसे *model*, *training*, *loss*), क्योंकि नौकरी और docs में यही शब्द चलते हैं.

## 🎬 Playlist

**YouTube playlist:** [Learn ML and DL in Hindi with Notes](https://www.youtube.com/playlist?list=PLHbct3qDT2Bs) (AKTU B.Tech: Machine Learning BCS055, Deep Learning BAI701). Videos जल्द आ रहे हैं.
Playlist का title और description: [`youtube/PLAYLIST.md`](youtube/PLAYLIST.md).

इसी क्रम में पढ़ें या देखें. हर lesson पिछले वाले पर बना है.
✅ = notes तैयार, ⏳ = जल्द आ रहा है.

### भाग 1: शुरुआत

| # | Lesson | Notes | Video |
|---|---|---|---|
| 1 | Machine Learning क्या है? | ⏳ | ⏳ |
| 2 | Python, NumPy और Pandas: ज़रूरी बातें | ⏳ | ⏳ |
| 3 | Data को समझना: mean, median, graphs | ⏳ | ⏳ |

### भाग 2: Machine Learning

| # | Lesson | Notes | Video |
|---|---|---|---|
| 4 | Linear Regression: सीधी रेखा से अंदाज़ा | ⏳ | ⏳ |
| 5 | Train और Test data: model की परीक्षा | ⏳ | ⏳ |
| 6 | Logistic Regression: हाँ या ना वाले सवाल | ⏳ | ⏳ |
| 7 | Decision Tree: सवाल पूछकर फ़ैसला | ⏳ | ⏳ |
| 8 | Random Forest: कई पेड़ों की राय | ⏳ | ⏳ |
| 9 | KNN: पड़ोसी जैसा होगा | ⏳ | ⏳ |
| 10 | K-Means: अपने आप groups बनाना | ⏳ | ⏳ |
| 11 | Overfitting: रट्टा मारने वाला model | ⏳ | ⏳ |
| 12 | Accuracy, Precision, Recall: model को नंबर देना | ⏳ | ⏳ |

### भाग 3: Deep Learning

| # | Lesson | Notes | Video |
|---|---|---|---|
| 13 | Neural Network क्या है? | ⏳ | ⏳ |
| 14 | Gradient Descent: पहाड़ से नीचे उतरना | ⏳ | ⏳ |
| 15 | PyTorch से पहला neural network | ⏳ | ⏳ |
| 16 | CNN: तस्वीरें पहचानना | ⏳ | ⏳ |
| 17 | RNN और LSTM: क्रम वाला data | ⏳ | ⏳ |
| 18 | Transformer और Attention | ⏳ | ⏳ |
| 19 | LLM (जैसे chatbots) कैसे काम करते हैं | ⏳ | ⏳ |

## Cover images

हर lesson का cover (1280x720, YouTube thumbnail size) `covers/` में है. बदलने के लिए `tools/make_covers.py` में title बदलें और `python tools/make_covers.py` चलाएँ.

![Playlist cover](covers/00_playlist.png)

## कैसे इस्तेमाल करें

1. ऊपर की playlist में lesson 1 से शुरू करें.
2. हर lesson का notes पढ़ें, फिर उसका Python example चलाएँ.
3. Examples चलाने के लिए: Python 3.10+ install करें, फिर `pip install numpy pandas scikit-learn matplotlib`. Deep Learning वाले lessons के लिए `pip install torch` भी.

## Folder

```
notes/      हर lesson की notes (Markdown)
examples/   हर lesson का Python code
```

## License

Notes और code सीखने-सिखाने के लिए free हैं. इस्तेमाल करें, बाँटें, बस इस repo का link दे दें.
