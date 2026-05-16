## 1 Environment & Dependencies 

### Please make sure your environment meets the following requirements:


1.  **Node.js** ≥ Latest stable version (**v20.19.5**)


2.  Initialized project:
  ```
 npm install
  ```
  
3.Install Dependencies & GSAP for animations:
```
npm install react react-dom vite @vitejs/plugin-react react-router-dom framer-motion gsap @gsap/react eslint eslint-plugin-react autoprefixer postcss

```


## 📁 Project file structure
```
📁 src
 ├── 📁 assets        # 静态资源文件（图片）
 ├── 📁 Compo         # 页面效果组件（动画、交互逻辑、文字字体特效等）
 ├── 📁 CSS           # 全局或模块化样式文件
 ├── 📁 Page          # 页面级组件（视图结构）
 ├──  App.css        # 主样式文件
 ├── App.jsx        # 应用根组件
 ├── index.css      # 全局样式入口
 └── main.jsx       # 应用入口文件（React 渲染点）
```
## 🧩 Import Rules

**All style imports should follow the unified format:**
```
../CSS/xxx.css
../Compo/xxx.jsx
../Page/xxx.jsx
```
**To keep `App.jsx` clean and organized, **each page should be written as an independent component file** under the `Page/` directory.**

---

Each page file must use **named export syntax** in the format below:  

Example:

In Home.jsx(under the  **Page file**):
```jsx

export default function HomePage() {
  return (
    <div>
      <h1>Home Page</h1>
    </div>
  );
}
```
In App.jsx:
```jsx
import HomePage from './Page/Home.jsx';
import Team_Intro from './Page/New_Team.jsx';
import ProjectIntro from './Page/Project_Intro.jsx';
```




