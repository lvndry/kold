"use client";

import { ReactNode, useState } from "react";
import styles from "./Tooltip.module.scss";

interface TooltipProps {
    children: ReactNode;
    content: string;
    position?: "top" | "bottom" | "left" | "right";
    delay?: number;
}

export default function Tooltip({
    children,
    content,
    position = "top",
    delay = 200
}: TooltipProps) {
    const [isVisible, setIsVisible] = useState(false);
    const [timeoutId, setTimeoutId] = useState<NodeJS.Timeout | null>(null);

    function handleMouseEnter() {
        if (timeoutId) {
            clearTimeout(timeoutId);
        }
        const id = setTimeout(() => setIsVisible(true), delay);
        setTimeoutId(id);
    }

    function handleMouseLeave() {
        if (timeoutId) {
            clearTimeout(timeoutId);
        }
        setIsVisible(false);
    }

    return (
        <div
            className={styles.tooltipContainer}
            onMouseEnter={handleMouseEnter}
            onMouseLeave={handleMouseLeave}
        >
            {children}
            {isVisible && (
                <div className={`${styles.tooltip} ${styles[position]}`}>
                    {content}
                    <div className={styles.arrow} />
                </div>
            )}
        </div>
    );
}
