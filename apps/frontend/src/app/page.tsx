
import UserPersonas from "@/components/about/UserPersonas";
import { about, baseURL, home } from "@/resources";
import { Button, Column, Flex, Heading, Icon, RevealFx, Schema, Text } from "@once-ui-system/core";

export default function Home() {
  return (
    <Column maxWidth="m" gap="xl" horizontal="center">
      <Schema
        as="webPage"
        baseURL={baseURL}
        path={home.path}
        title={home.title}
        description={home.description}
        image={`/api/og/generate?title=${encodeURIComponent(home.title)}`}
        author={{
          name: "Kold",
          url: `${baseURL}${about.path}`,
          image: `${baseURL}/images/avatar.jpg`,
        }}
      />

      {/* Hero Section */}
      <Column fillWidth paddingY="24" gap="m">
        <Column maxWidth="s">
          <RevealFx translateY="4" fillWidth horizontal="start" paddingBottom="16">
            <Heading wrap="balance" variant="display-strong-l">
              Cold Messaging Made Easy
            </Heading>
          </RevealFx>
          <RevealFx translateY="8" delay={0.2} fillWidth horizontal="start" paddingBottom="32">
            <Text wrap="balance" onBackground="neutral-weak" variant="heading-default-xl">
              Build relationships that lead to opportunities. Send personalized cold messages that actually get responses.
            </Text>
          </RevealFx>
          <RevealFx paddingTop="12" delay={0.4} horizontal="start" paddingLeft="12">
            <Flex gap="m" wrap>
              <Button
                id="generate"
                data-border="rounded"
                href="/generate"
                variant="primary"
                size="l"
                weight="default"
                arrowIcon
              >
                <Flex gap="8" vertical="center" paddingRight="4">
                  Try Kold Now
                </Flex>
              </Button>
              <Button
                id="about"
                data-border="rounded"
                href={about.path}
                variant="secondary"
                size="l"
                weight="default"
              >
                <Flex gap="8" vertical="center" paddingRight="4">
                  Learn More
                </Flex>
              </Button>
            </Flex>
          </RevealFx>
        </Column>
      </Column>

      {/* Social Proof Section */}
      <RevealFx translateY="16" delay={0.6}>
        <Column fillWidth padding="l" background="neutral-alpha-weak" radius="m" border="neutral-alpha-medium">
          <Text variant="body-strong-s" onBackground="neutral-strong" marginBottom="m">
            Trusted by professionals worldwide
          </Text>
          <Flex fillWidth gap="m" wrap horizontal="center">
            <Flex
              flex={1}
              padding="m"
              background="neutral-alpha-weak"
              radius="m"
              border="neutral-alpha-medium"
              vertical="center"
              horizontal="center"
              gap="s"
            >
              <Column horizontal="center">
                <Text variant="heading-strong-l" onBackground="brand-strong">
                  10x
                </Text>
                <Text variant="body-default-xs" onBackground="neutral-weak" style={{ textAlign: "center" }}>
                  Higher success rate with referrals vs. job boards
                </Text>
              </Column>
            </Flex>
            <Flex
              flex={1}
              padding="m"
              background="neutral-alpha-weak"
              radius="m"
              border="neutral-alpha-medium"
              vertical="center"
              horizontal="center"
              gap="s"
            >
              <Column horizontal="center">
                <Text variant="heading-strong-l" onBackground="brand-strong">
                  85%
                </Text>
                <Text variant="body-default-xs" onBackground="neutral-weak" style={{ textAlign: "center" }}>
                  Higher response rate with personalized messages
                </Text>
              </Column>
            </Flex>
            <Flex
              flex={1}
              padding="m"
              background="neutral-alpha-weak"
              radius="m"
              border="neutral-alpha-medium"
              vertical="center"
              horizontal="center"
              gap="s"
            >
              <Column horizontal="center">
                <Text variant="heading-strong-l" onBackground="brand-strong">
                  3x
                </Text>
                <Text variant="body-default-xs" onBackground="neutral-weak" style={{ textAlign: "center" }}>
                  Better ROI on networking investment
                </Text>
              </Column>
            </Flex>
          </Flex>
        </Column>
      </RevealFx>

      {/* User Personas Section */}
      <RevealFx translateY="16" delay={0.8}>
        <UserPersonas />
      </RevealFx>

      {/* How It Works Section */}
      <RevealFx translateY="16" delay={1.0}>
        <Column fillWidth gap="l">
          <Heading as="h2" variant="display-strong-s" marginBottom="m">
            How Kold Works
          </Heading>
          <Flex fillWidth gap="l" mobileDirection="column">
            <Column flex={1} padding="l" background="neutral-alpha-weak" radius="m" border="neutral-alpha-medium" gap="m">
              <Flex
                background="brand-alpha-medium"
                radius="full"
                padding="m"
                vertical="center"
                horizontal="center"
                fitWidth
              >
                <Icon name="search" onBackground="brand-strong" />
              </Flex>
              <Text variant="heading-strong-m">Profile Analysis</Text>
              <Text variant="body-default-m" onBackground="neutral-weak">
                Our AI analyzes LinkedIn profiles to understand the recipient&apos;s background, interests, and recent activity.
              </Text>
            </Column>
            <Column flex={1} padding="l" background="neutral-alpha-weak" radius="m" border="neutral-alpha-medium" gap="m">
              <Flex
                background="brand-alpha-medium"
                radius="full"
                padding="m"
                vertical="center"
                horizontal="center"
                fitWidth
              >
                <Icon name="message" onBackground="brand-strong" />
              </Flex>
              <Text variant="heading-strong-m">Personalized Messages</Text>
              <Text variant="body-default-m" onBackground="neutral-weak">
                Generate unique, compelling messages that reference specific details from the recipient&apos;s profile and experience.
              </Text>
            </Column>
            <Column flex={1} padding="l" background="neutral-alpha-weak" radius="m" border="neutral-alpha-medium" gap="m">
              <Flex
                background="brand-alpha-medium"
                radius="full"
                padding="m"
                vertical="center"
                horizontal="center"
                fitWidth
              >
                <Icon name="check" onBackground="brand-strong" />
              </Flex>
              <Text variant="heading-strong-m">Proven Templates</Text>
              <Text variant="body-default-m" onBackground="neutral-weak">
                Built on successful cold messaging strategies that have helped thousands of people build meaningful professional relationships.
              </Text>
            </Column>
          </Flex>
        </Column>
      </RevealFx>

      {/* CTA Section */}
      <RevealFx translateY="16" delay={1.2}>
        <Column fillWidth padding="xl" background="brand-alpha-weak" radius="l" border="brand-alpha-medium" gap="m" horizontal="center">
          <Heading as="h2" variant="display-strong-s" style={{ textAlign: "center" }}>
            Ready to Transform Your Networking?
          </Heading>
          <Text variant="body-default-l" onBackground="neutral-weak" style={{ textAlign: "center" }}>
            Join thousands of professionals who are already building meaningful relationships through personalized cold messaging.
          </Text>
          <Button
            href="/generate"
            variant="primary"
            size="l"
            weight="default"
            arrowIcon
          >
            <Flex gap="8" vertical="center" paddingRight="4">
              Start Generating Messages
            </Flex>
          </Button>
        </Column>
      </RevealFx>
    </Column>
  );
}
