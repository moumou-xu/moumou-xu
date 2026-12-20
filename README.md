# 👋 Hi, I'm Junhon Xu

[Projects](#selected-projects) · [Education](#education) · [Technical stack](#technical-stack) · [Activity](#github-activity)

I work on **computer vision for medical imaging**, with a focus on spatial transcriptomics.

How much of a tissue slide does a model need to see to predict gene expression at a single spot? I explore this question using H&E images, spatial graphs and whole-slide Transformers.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/snake-dark.svg">
  <img src="./assets/snake.svg" width="100%" alt="A snake follows the active days on my GitHub contribution calendar.">
</picture>

## Selected projects

### [st_pre](https://github.com/moumou-xu/st_pre) · Spatial context in tissue slides

I use a Transformer to connect distant regions of a slide and a graph network to connect neighboring spots. The model predicts expression for 785 genes at each spot.

### [deepspot_test](https://github.com/moumou-xu/deepspot_test) · DeepSpot experiments

I run DeepSpot locally on HER2ST and Visium data. In one experiment with 4,898 spots, I reserve part of the slide for testing to see how well the model predicts expression in unseen tissue.

### [seekdb](https://github.com/moumou-xu/seekdb) · Search databases

I’m also interested in how databases combine vector similarity, full-text search and SQL filters. This is my fork of [OceanBase seekdb](https://github.com/oceanbase/seekdb).

## Education

**[Nanjing University of Information Science and Technology](https://www.nuist.edu.cn/)**<br>
Master’s research · Computer Vision for Medical Imaging

**[Henan University of Science and Technology](https://english.haust.edu.cn/)**<br>
Bachelor’s degree in Software Engineering

<a name="technical-stack"></a>

## 🔧 Technical Stack (Still Expanding)

For my **master’s research at NUIST**, I work on predicting gene expression from tissue images. In [st_pre](https://github.com/moumou-xu/st_pre), I use a frozen UNI encoder to turn each image patch into 1,024 features, then combine them with the spot’s position on the slide.

![Python](./assets/python.svg) ![PyTorch](./assets/pytorch.svg) ![torchvision](./assets/torchvision.svg)

In [deepspot_test](https://github.com/moumou-xu/deepspot_test), I focus on **data preparation and evaluation**. I check that the image patches line up with the measured spots and compare predictions with gene expression measurements in a held-out region.

![NumPy](./assets/numpy.svg) ![pandas](./assets/pandas.svg) ![SciPy](./assets/scipy.svg) ![scikit-learn](./assets/scikit.svg)

As a **software engineering undergraduate at HAUST**, I built web applications with Vue.js on the front end, Spring Boot on the back end and MySQL for storage.

![HTML5](./assets/html.svg) ![CSS](./assets/css.svg) ![JavaScript](./assets/js.svg) ![Vue.js](./assets/vue.svg) ![Spring Boot](./assets/spring.svg) ![MySQL](./assets/mysql.svg)

I also built **WeChat Mini Programs**, working on mobile interfaces and navigation within WeChat.

![WeChat Mini Programs](./assets/wechat.svg)

**Tools I use for development and research**

![VS Code](./assets/vscode.svg) ![PyCharm](./assets/pycharm.svg) ![IntelliJ IDEA](./assets/idea.svg) ![Git](./assets/git.svg) ![Linux](./assets/linux.svg) ![Docker](./assets/docker.svg) ![LaTeX](./assets/latex.svg)

<!-- weekly:start -->
<!-- weekly:end -->

<!-- blog:start -->
<!-- blog:end -->

## GitHub activity

<!-- activity:start -->
- 2026-12-07 · [deepspot_test](https://github.com/moumou-xu/deepspot_test) · Created the `main` branch
- 2026-11-27 · [st_pre](https://github.com/moumou-xu/st_pre) · Created the `master` branch
<!-- activity:end -->

[View all repositories](https://github.com/moumou-xu?tab=repositories)
