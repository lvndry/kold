"use client";

import { Column, Text } from "@once-ui-system/core";
import { useEffect, useState } from "react";

interface LoadingStep {
    id: string;
    text: string;
    icon: string;
}

interface LoadingStepsProps {
    steps: LoadingStep[];
    interval?: number;
}

export default function LoadingSteps({ steps, interval = 2000 }: LoadingStepsProps) {
    const [currentStepIndex, setCurrentStepIndex] = useState(0);
    const [isTransitioning, setIsTransitioning] = useState(false);

    useEffect(() => {
        const timer = setInterval(() => {
            setIsTransitioning(true);

            setTimeout(() => {
                setCurrentStepIndex((prev) => (prev + 1) % steps.length);
                setIsTransitioning(false);
            }, 300);
        }, interval);

        return () => clearInterval(timer);
    }, [steps.length, interval]);

    const currentStep = steps[currentStepIndex];

    return (
        <Column gap="m" fillWidth horizontal="center" paddingY="xl">
            <div
                style={{
                    fontSize: "3rem",
                    opacity: isTransitioning ? 0.3 : 1,
                    transform: isTransitioning ? "scale(0.8)" : "scale(1)",
                    transition: "all 0.3s ease-in-out",
                    marginBottom: "1rem"
                }}
            >
                {currentStep.icon}
            </div>

            <Text
                variant="body-default-m"
                onBackground="neutral-medium"
                align="center"
                style={{
                    opacity: isTransitioning ? 0.3 : 1,
                    transform: isTransitioning ? "translateY(10px)" : "translateY(0)",
                    transition: "all 0.3s ease-in-out",
                    minHeight: "1.5rem"
                }}
            >
                {currentStep.text}
            </Text>

            {/* Progress dots */}
            <div style={{ display: "flex", gap: "0.5rem", marginTop: "1rem" }}>
                {steps.map((_, index) => (
                    <div
                        key={index}
                        style={{
                            width: "8px",
                            height: "8px",
                            borderRadius: "50%",
                            backgroundColor: index === currentStepIndex ? "var(--color-brand-strong)" : "var(--color-neutral-alpha-weak)",
                            transition: "background-color 0.3s ease-in-out",
                            transform: index === currentStepIndex ? "scale(1.2)" : "scale(1)",
                        }}
                    />
                ))}
            </div>
        </Column>
    );
}
