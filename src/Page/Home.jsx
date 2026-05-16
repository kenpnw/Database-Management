import MagicBento from '../Compo/MagicBento.jsx'
import TextType from '../Compo/Title.jsx';
import { motion } from "framer-motion";

export default function HomePage() {
    return (
        <motion.div
            initial={{ opacity: 0, y: -20 }}
            animate={{ opacity: 1, y: 0 }}
            exit={{ opacity: 0, y: 20 }}
            transition={{ duration: 0.6 }}

        >
            <div style={{
                fontSize: "3rem",
                fontWeight: "bold",
                color: "#fff",
                textAlign: "center"
            }}>
        <TextType
            text={["If we have data, let’s look at data. If all we have are opinions, let’s go with mine.\n"]}
            typingSpeed={75}
            pauseDuration={100}
            showCursor={false}
            cursorCharacter="|"

        />
            </div>
            <div style={{ marginTop: "3rem", width: "100%" }}>
        <MagicBento
            textAutoHide={true}
            enableStars={true}
            enableSpotlight={true}
            enableBorderGlow={true}
            enableTilt={true}
            enableMagnetism={true}
            clickEffect={true}
            spotlightRadius={300}
            particleCount={12}
            glowColor="132, 0, 255"
        />
                </div>
        </motion.div>
    )
}