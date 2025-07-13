"use client";

import { Button, Column, Flex, Heading, Text } from "@once-ui-system/core";
import { useState } from "react";

interface UserPersona {
  id: string;
  title: string;
  subtitle: string;
  description: string;
  reason: string;
  icon: string;
  stats: {
    label: string;
    value: string;
    description: string;
  }[];
}

const userPersonas: UserPersona[] = [
  {
    id: "job-seekers",
    title: "Job Seekers",
    subtitle: "Stand out from the crowd",
    description: "Cold messaging gets results — job seekers who reach out directly are hired at significantly higher rates than those who apply the traditional way.",
    reason: "It helps them bypass the noise and connect directly with decision-makers.",
    icon: "briefcase",
    stats: [
      {
        label: "10x Higher",
        value: "10x",
        description: "More likely to get hired with referrals vs. job board applications"
      },
      {
        label: "5% Response Rate",
        value: "8%",
        description: "Average response rate for traditional job applications"
      },
    ]
  },
  {
    id: "recruiters",
    title: "Recruiters",
    subtitle: "Cut through the noise",
    description: "Top candidates get approached daily. If your message sounds like everyone else's, it gets ignored.",
    reason: "It helps them stand out from the noise and get noticed.",
    icon: "users",
    stats: [
      {
        label: "3-5% Response",
        value: "3-5%",
        description: "Response rate for generic outreach messages"
      },
      {
        label: "85% Success",
        value: "85%",
        description: "Higher response rate with personalized messages"
      }
    ]
  },
  {
    id: "founders",
    title: "Founders",
    subtitle: "Make every message count",
    description: "You only have one chance to impress your future client. It better be with an amazing message.",
    reason: "It helps them stand out from the noise and get noticed.",
    icon: "rocket",
    stats: [
      {
        label: "1st Impression",
        value: "1st",
        description: "You only get one chance to make a lasting impression"
      },
      {
        label: "60% Higher",
        value: "60%",
        description: "Response rate for personalized business outreach"
      },
      {
        label: "3x ROI",
        value: "3x",
        description: "Better return on networking investment with cold messaging"
      }
    ]
  }
];

function UserPersonas() {
  const [activeTab, setActiveTab] = useState("job-seekers");

  const activePersona = userPersonas.find(persona => persona.id === activeTab);

  return (
    <Column fillWidth gap="l" marginBottom="xl">
      <Heading as="h2" variant="display-strong-s" marginBottom="m">
        Who Uses Kold?
      </Heading>

      {/* Tab Navigation */}
      <Flex fillWidth gap="m" wrap>
        {userPersonas.map((persona) => (
          <Button
            key={persona.id}
            variant={activeTab === persona.id ? "primary" : "secondary"}
            onClick={() => setActiveTab(persona.id)}
            prefixIcon={persona.icon}
            label={persona.title}
            size="m"
          />
        ))}
      </Flex>

      {/* Active Tab Content */}
      {activePersona && (
        <Column
          fillWidth
          padding="l"
          background="neutral-alpha-weak"
          radius="m"
          border="neutral-alpha-medium"
          gap="m"
        >
          <Flex gap="m" vertical="center">
            <Flex
              background="brand-alpha-medium"
              radius="full"
              padding="m"
              vertical="center"
              horizontal="center"
            >
              <Text variant="heading-strong-m" onBackground="brand-strong">
                {activePersona.title}
              </Text>
            </Flex>
            <Column flex={1}>
              <Text variant="heading-strong-m" marginBottom="4">
                {activePersona.subtitle}
              </Text>
              <Text variant="body-default-m" onBackground="neutral-weak">
                {activePersona.description}
              </Text>
            </Column>
          </Flex>

          {/* Statistics Section */}
          <Column fillWidth gap="m">
            <Text variant="body-strong-s" onBackground="neutral-strong">
              The Numbers:
            </Text>
            <Flex fillWidth gap="m" wrap>
              {activePersona.stats.map((stat, index) => (
                <Flex
                  key={index}
                  flex={1}
                  padding="m"
                  background="neutral-alpha-weak"
                  radius="m"
                  border="neutral-alpha-medium"
                  vertical="center"
                  horizontal="center"
                  gap="s"
                  style={{ boxSizing: "border-box" }} // Ensure padding is included in width
                >
                  <Column horizontal="center">
                    <Text variant="heading-strong-l" onBackground="brand-strong">
                      {stat.value}
                    </Text>
                    <Text
                      variant="body-default-xs"
                      onBackground="neutral-weak"
                      style={{
                        whiteSpace: "normal",
                        overflowWrap: "break-word",
                        textAlign: "center",
                      }}
                    >
                      {stat.description}
                    </Text>
                  </Column>
                </Flex>
              ))}
            </Flex>
          </Column>
        </Column>
      )}
    </Column>
  );
}

export default UserPersonas;
