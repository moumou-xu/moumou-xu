# 👋 Hi there, I’m Xu Junhao.

I like learning by building things. Lately, I’ve been curious about how AI models learn from images, audio and video.

I work on **computer vision for medical imaging**, with a focus on **spatial transcriptomics**.

How much of a tissue slide does a model need to see to predict gene expression at a single spot? That’s the question behind my current experiments.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/snake-dark.svg">
  <img src="./assets/snake.svg" width="100%" alt="A snake follows the active days on my GitHub contribution calendar.">
</picture>

- 🔭 I focus on **software development, AI and open-source projects**.
- 🌱 I’m learning how **cross-modal vision models** connect images with other kinds of data.
- 🤝 I’m **open to collaboration** on computer vision, AI tools and open-source software.
- 🥅 **2026 goal** · Build a balanced daily routine, study consistently and take better care of my physical health.

<a name="technical-stack"></a>

## 🔧 Technical Stack (Still Expanding)

I started out building web applications and WeChat Mini Programs. During my internship at [iFLYTEK](https://www.iflytek.com/en/about-us/about.html), I helped train a model on audio and video. My **master’s research at NUIST** pairs pathology images with gene expression measurements.

In [st_pre](https://github.com/moumou-xu/st_pre), I use a frozen **UNI** encoder to extract 1,024 features from each H&E image patch. A **whole-slide Transformer** connects distant regions, while a **graph neural network** links neighboring spots. Together they help predict expression for 785 genes at each spot.

![Python](./assets/python.svg) ![PyTorch](./assets/pytorch.svg) ![torchvision](./assets/torchvision.svg) ![CUDA 12.1](./assets/cuda.svg) ![Anaconda](./assets/anaconda.svg)

I evaluate predictions **one gene at a time** across the slide. Mean absolute error tells me how far predictions are from the measurements. Spearman correlation tells me whether the model ranks spots in the right order.

In [deepspot_test](https://github.com/moumou-xu/deepspot_test), I run **DeepSpot** on HER2ST and Visium data. For one Visium slide with 4,898 spots, I hold out about 20% by location to test how well the model performs in a region it hasn’t seen.

![NumPy](./assets/numpy.svg) ![pandas](./assets/pandas.svg) ![SciPy](./assets/scipy.svg) ![scikit-learn](./assets/scikit.svg)

During my **software engineering degree at HAUST**, I built web applications from the browser to the database. I wrote the interfaces in **Vue.js**, handled requests in **Spring Boot** and stored application data in **MySQL**.

![HTML5](./assets/html.svg) ![CSS](./assets/css.svg) ![JavaScript](./assets/js.svg) ![Vue.js](./assets/vue.svg) ![Spring Boot](./assets/spring.svg) ![MySQL](./assets/mysql.svg)

I also built **WeChat Mini Programs**, adapting layouts and navigation for mobile screens.

![WeChat Mini Programs](./assets/wechat.svg)

**Other tools I use** for development, version control and writing

![VS Code](./assets/vscode.svg) ![PyCharm](./assets/pycharm.svg) ![IntelliJ IDEA](./assets/idea.svg) ![Git](./assets/git.svg) ![Linux](./assets/linux.svg) ![Docker](./assets/docker.svg) ![LaTeX](./assets/latex.svg)

## 🎓 Education & Work Experience

- **Education**
  - **Master’s studies** · [Nanjing University of Information Science and Technology](https://www.nuist.edu.cn/) (NUIST)<br>
    Research focus · Computer vision for medical imaging and spatial transcriptomics.
  - **Bachelor’s degree in Software Engineering** · [Henan University of Science and Technology](https://english.haust.edu.cn/) (HAUST)
- **Work Experience**
  - **Intern** · [iFLYTEK](https://www.iflytek.com/en/about-us/about.html)<br>
    Contributed to training a **large multimodal model** that processes audio and video.

<!-- weekly:start -->
<!-- weekly:end -->

<!-- blog:start -->
<!-- blog:end -->

## ⚡ GitHub Activity

<!-- activity:start -->
- 2026-12-07 · [deepspot_test](https://github.com/moumou-xu/deepspot_test) · Created the `main` branch
- 2026-11-27 · [st_pre](https://github.com/moumou-xu/st_pre) · Created the `master` branch
<!-- activity:end -->

[View all repositories](https://github.com/moumou-xu?tab=repositories)
