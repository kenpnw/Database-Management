import './App.css'
import { BrowserRouter as Router, Routes, Route } from "react-router-dom";
import './App.css'
import { AnimatePresence } from "framer-motion";

import HomePage from './Page/Home.jsx';
import Team_Intro from "./Page/New_Team.jsx";
import ProjectIntro from "./Page/Project_Intro.jsx";

function App() {
    return (
        <Router>
            <Routes>
                <Route path="/ProjectIntro" element={<ProjectIntro />} />
                <Route path="/home" element={<HomePage />} />
                <Route path="/team_intro" element={<Team_Intro />} />
            </Routes>
        </Router>
    )
}

export default App
