import { useEffect } from "react";

export default function TrailerModal({ videoKey, onClose }) {
  useEffect(() => {
    const handleKey = (e) => {
      if (e.key === "Escape") onClose();
    };
    document.addEventListener("keydown", handleKey);
    return () => document.removeEventListener("keydown", handleKey);
  }, [onClose]);

  const styles = {
    overlay: {
      position: "fixed",
      inset: 0,
      backgroundColor: "rgba(0,0,0,0.92)",
      zIndex: 9999,
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      padding: "1rem",
    },
    container: {
      position: "relative",
      width: "100%",
      maxWidth: "900px",
      aspectRatio: "16/9",
      backgroundColor: "#000",
      borderRadius: "12px",
      overflow: "hidden",
    },
    iframe: { width: "100%", height: "100%", border: "none" },
    closeBtn: {
      position: "absolute",
      top: "-40px",
      right: "0",
      backgroundColor: "transparent",
      color: "#fff",
      border: "none",
      fontSize: "1.5rem",
      cursor: "pointer",
      padding: "0.5rem",
    },
  };

  return (
    <div style={styles.overlay} onClick={onClose}>
      <div style={styles.container} onClick={(e) => e.stopPropagation()}>
        <button style={styles.closeBtn} onClick={onClose}>
          ✕ Close
        </button>
        <iframe
          style={styles.iframe}
          src={"https://www.youtube.com/embed/" + videoKey + "?autoplay=1"}
          allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture"
          allowFullScreen
        />
      </div>
    </div>
  );
}
