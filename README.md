# Magazine PDF Skill

把研究、案例或品牌材料制作成一本可翻阅的杂志式 PDF。它把选题、逐章证据、图文叙事、版式节奏和 PDF 校验放进一套可复用的流程。

## 案例选页

点击图片查看整页。以下为现有杂志 PDF 的精选页面。

| 《有自己的样子》 · 品牌独立站设计志 |  |  |
| --- | --- | --- |
| <a href="gallery/brand-cover.jpg"><img src="gallery/brand-cover.jpg" alt="朱红台灯与深色背景的封面" width="240"></a> | <a href="gallery/brand-photography.jpg"><img src="gallery/brand-photography.jpg" alt="同一盏灯的三种商品摄影" width="240"></a> | <a href="gallery/brand-interaction.jpg"><img src="gallery/brand-interaction.jpg" alt="加购流程的手机端三帧分镜" width="240"></a> |
| **封面** · 用一个物件建立全刊气质 | **摄影专题** · 主图、尺度图与材质图各自回答一个问题 | **交互专题** · 把一次加购拆成开始、等待和完成 |

| 《看见微观》 · 益生菌企业官网设计志 |  |
| --- | --- |
| <a href="gallery/microbiome-cover.jpg"><img src="gallery/microbiome-cover.jpg" alt="显微意象与深绿底色的封面" width="320"></a> | <a href="gallery/microbiome-art-direction.jpg"><img src="gallery/microbiome-art-direction.jpg" alt="科学品牌的摄影和色彩语言" width="320"></a> |
| **封面** · 让透光纹理承接科学主题 | **美术指导** · 明确概念图、纪实照与数据图的职责 |

| 《从一株菌，到一门产业》 · 善恩康企业官网设计志 |  |
| --- | --- |
| <a href="gallery/company-cover.jpg"><img src="gallery/company-cover.jpg" alt="以洁净生产空间为主图的封面" width="320"></a> | <a href="gallery/company-identity.jpg"><img src="gallery/company-identity.jpg" alt="用既有蓝绿品牌色连接照片与网页组件" width="320"></a> |
| **封面** · 用生产空间带出产业尺度 | **品牌延展** · 把既有识别色转成网页和图注里的规则 |

## 安装到 Codex

对 Codex 发送这句话即可调用 Skill Installer：

```text
用 $skill-installer 安装 https://github.com/xinxinrana/magazine-pdf-skill/tree/main/skills/magazine-pdf
```

也可以在终端运行：

```sh
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-installer/scripts/install-skill-from-github.py" \
  --repo xinxinrana/magazine-pdf-skill --path skills/magazine-pdf
```

重新打开 Codex 后试用：

> 用 $magazine-pdf 将这组研究资料做成 8–12 页的中文专题杂志 PDF。面向第一次做品牌官网的人，以一个案例贯穿。用图解释关键判断，提供可点击目录和参考链接。

## 运行示范版

仓库内附可直接修改的四页 HTML 样刊，包含封面、卷首目录、摄影专题和交互分镜。中文字体随系统可用字体回退。建议具备宋体和黑体，或 Noto Serif CJK SC 与 Noto Sans CJK SC。导出脚本使用 Python 3.9+、Chrome 或 Chromium、Poppler 的 `pdfinfo`，无需 Python 第三方包。

```sh
cd skills/magazine-pdf
python3 scripts/render_pdf.py assets/starter.html magazine-demo.pdf --expect-pages 4
```

- [Skill 指令](skills/magazine-pdf/SKILL.md)
- [编辑、版式与验收指南](skills/magazine-pdf/references/editorial-layout.md)

Skill、脚本和 HTML 样刊按 [MIT License](LICENSE) 提供。案例截图供版式展示，内含第三方标志或档案影像时保留其相应权利与来源。
