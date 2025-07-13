"use client";

import LoadingSteps from "@/components/LoadingSteps";
import { baseURL, generate } from "@/resources";
import {
  Button,
  Column,
  Flex,
  Heading,
  Input,
  RevealFx,
  Schema,
  Tag,
  Text
} from "@once-ui-system/core";
import { useState } from "react";
import Markdown from "react-markdown";

type MessageType = "hiring" | "be_hired" | "cold_introduction";

interface GeneratePageProps { }

export default function GeneratePage({ }: GeneratePageProps) {
  const [profileUrl, setProfileUrl] = useState("");
  const [selectedType, setSelectedType] = useState<MessageType | null>(null);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [generatedMessage, setGeneratedMessage] = useState<string | null>(null);

  function handleSubmit() {
    if (!profileUrl.trim()) {
      setError("Please enter a LinkedIn profile URL");
      return;
    }

    if (!selectedType) {
      setError("Please select a message type");
      return;
    }

    setIsLoading(true);
    setError(null);
    setGeneratedMessage(null);

    fetch("/api/kold/message", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        profile_url: profileUrl.trim(),
        type: selectedType,
      }),
    })
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to generate message");
        }
        return response.json();
      })
      .then((data) => {
        setGeneratedMessage(data.cold_message || "Message generated successfully!");
      })
      .catch((err) => {
        setError("Failed to generate message. Please try again.");
      })
      .finally(() => {
        setIsLoading(false);
      });
  }

  function handleKeyPress(event: React.KeyboardEvent) {
    if (event.key === "Enter") {
      handleSubmit();
    }
  }

  const messageTypes: { type: MessageType; label: string; description: string; }[] = [
    {
      type: "hiring",
      label: "Hiring",
      description: "Looking to hire someone"
    },
    {
      type: "be_hired",
      label: "Be Hired",
      description: "Looking for job opportunities"
    },
    {
      type: "cold_introduction",
      label: "Cold Introduction",
      description: "Making a professional connection"
    }
  ];

  return (
    <Column gap="xl" horizontal="center">
      <Schema
        as="webPage"
        baseURL={baseURL}
        path={generate.path}
        title={generate.title}
        description={generate.description}
        image={`/api/og/generate?title=${encodeURIComponent(generate.title)}`}
        author={{
          name: "Kold",
          url: `${baseURL}/about`,
          image: `${baseURL}/images/avatar.jpg`,
        }}
      />

      <Column fillWidth horizontal="center">
        <RevealFx translateY="4" fillWidth horizontal="center" paddingBottom="16">
          <Heading wrap="balance" variant="display-strong-l" align="center">
            Generate Cold Messages
          </Heading>
        </RevealFx>

        <RevealFx translateY="8" delay={0.2} fillWidth horizontal="center" paddingBottom="32">
          <Text wrap="balance" onBackground="neutral-weak" variant="heading-default-xl" align="center">
            Create personalized cold messages for LinkedIn profiles
          </Text>
        </RevealFx>

        <RevealFx translateY="12" delay={0.4} fillWidth horizontal="center">
          <Column gap="l" fillWidth>
            {/* LinkedIn URL Input */}
            <Column gap="m" fillWidth>
              <Text variant="heading-strong-m" onBackground="neutral-strong">
                LinkedIn Profile URL
              </Text>
              <Input
                id="profile-url"
                placeholder="https://linkedin.com/in/"
                value={profileUrl}
                onChange={(e) => setProfileUrl(e.target.value)}
                onKeyDown={handleKeyPress}
                errorMessage={error}
              />
            </Column>

            {/* Message Type Selection */}
            <Column gap="m" fillWidth>
              <Text variant="heading-strong-m" onBackground="neutral-strong">
                Message Type
              </Text>
              <Flex gap="m" wrap>
                {messageTypes.map((messageType) => (
                  <Tag
                    key={messageType.type}
                    variant={selectedType === messageType.type ? "brand" : "neutral"}
                    onClick={() => setSelectedType(messageType.type)}
                    style={{ cursor: "pointer" }}
                    title={messageType.description}
                  >
                    {messageType.label}
                  </Tag>
                ))}
              </Flex>
            </Column>

            {/* Submit Button */}
            <Button
              size="l"
              variant="primary"
              onClick={handleSubmit}
              disabled={isLoading || !profileUrl.trim() || !selectedType}
              fillWidth
            >
              {isLoading ? "Generating..." : "Generate Message"}
            </Button>

            {/* Loading Animation */}
            {isLoading && (
              <RevealFx translateY="8" delay={0.1} fillWidth horizontal="center">
                <LoadingSteps
                  steps={[
                    {
                      id: "analyzing",
                      text: "Analyzing LinkedIn profile...",
                      icon: "🔍"
                    },
                    {
                      id: "researching",
                      text: "Researching background and experience...",
                      icon: "📚"
                    },
                    {
                      id: "crafting",
                      text: "Crafting personalized message...",
                      icon: "✍️"
                    },
                    {
                      id: "polishing",
                      text: "Polishing and optimizing...",
                      icon: "✨"
                    },
                    {
                      id: "finalizing",
                      text: "Finalizing your message...",
                      icon: "🎯"
                    }
                  ]}
                  interval={1800}
                />
              </RevealFx>
            )}

            {/* Generated Message Display */}
            {generatedMessage && (
              <RevealFx translateY="8" delay={0.2} fillWidth horizontal="center">
                <Column
                  gap="m"
                  fillWidth
                  padding="l"
                  background="surface"
                  border="neutral-alpha-weak"
                  radius="m"
                >
                  <Text variant="heading-strong-m" onBackground="neutral-strong">
                    Your Generated Message
                  </Text>
                  <Markdown>
                    {generatedMessage}
                  </Markdown>
                  <Button
                    size="m"
                    variant="secondary"
                    onClick={() => {
                      navigator.clipboard.writeText(generatedMessage);
                    }}
                    style={{ alignSelf: "flex-start" }}
                  >
                    Copy to Clipboard
                  </Button>
                </Column>
              </RevealFx>
            )}
          </Column>
        </RevealFx>
      </Column>
    </Column>
  );
}
