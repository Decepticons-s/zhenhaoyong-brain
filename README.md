# zhenhaoyong-brain

抖音号“克劳德真好用”的知识库。按 Karpathy 的 [LLM Wiki](https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f) 模式，把收藏和喜欢提炼成互相链接的知识页，用 Obsidian 阅读。

从 [vault/index.md](vault/index.md) 开始看，工作方式见 [AGENTS.md](AGENTS.md)。

## 重建 `.local/`

```bash
pip install --target .local/lib -r requirements.txt   # Python 3.12
mkdir -p .local/sv
B=https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17/resolve/main
curl -fL -o .local/sv/model.int8.onnx $B/model.int8.onnx
curl -fL -o .local/sv/tokens.txt $B/tokens.txt
curl -fL -o .local/silero_vad.onnx https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/silero_vad.onnx
```

媒体缓存 `.local/cache/` 来自抖音网页版，链接会过期，丢失后需要重新读取收藏页和喜欢页。
