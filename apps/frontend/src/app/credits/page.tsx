import { baseURL } from "@/resources";
import { Button, Column, Flex, Heading, Meta, Schema, Text } from "@once-ui-system/core";

export async function generateMetadata() {
  return Meta.generate({
    title: "Credits - Kold",
    description: "Acknowledgments and credits for Kold",
    baseURL: baseURL,
    image: `/api/og/generate?title=${encodeURIComponent("Credits - Kold")}`,
    path: "/credits",
  });
}

export default function Credits() {
  return (
    <Column maxWidth="m" gap="xl" horizontal="center">
      <Schema
        as="webPage"
        baseURL={baseURL}
        title="Credits - Kold"
        description="Acknowledgments and credits for Kold"
        path="/credits"
        image={`/api/og/generate?title=${encodeURIComponent("Credits - Kold")}`}
        author={{
          name: "Kold",
          url: `${baseURL}/about`,
          image: `${baseURL}/images/avatar.jpg`,
        }}
      />

      <Column fillWidth paddingY="24" gap="m">
        <Column maxWidth="s">
          <Heading wrap="balance" variant="display-strong-l">
            Credits
          </Heading>
          <Text wrap="balance" onBackground="neutral-weak" variant="heading-default-xl">
            Special thanks to the amazing tools and libraries that make Kold possible.
          </Text>
        </Column>
      </Column>

      <Column fillWidth gap="l">
        <Column fillWidth padding="l" background="neutral-alpha-weak" radius="m" border="neutral-alpha-medium" gap="m">
          <Flex gap="m" vertical="center">
            <Flex
              background="brand-alpha-medium"
              radius="full"
              padding="m"
              vertical="center"
              horizontal="center"
            >
              <Text variant="heading-strong-m" onBackground="brand-strong">
                UI
              </Text>
            </Flex>
            <Column flex={1}>
              <Text variant="heading-strong-m" marginBottom="4">
                Once UI
              </Text>
              <Text variant="body-default-m" onBackground="neutral-weak">
                A customizable design system that provides the foundation for Kold&apos;s beautiful and consistent user interface.
              </Text>
            </Column>
          </Flex>

          <Flex gap="m" wrap>
            <Button
              href="https://once-ui.com"
              variant="secondary"
              size="s"
              weight="default"
              prefixIcon="external"
            >
              Visit Once UI
            </Button>
            <Button
              href="https://github.com/once-ui/once-ui"
              variant="secondary"
              size="s"
              weight="default"
              prefixIcon="github"
            >
              GitHub Repository
            </Button>
          </Flex>
        </Column>
      </Column>

      <Flex fillWidth horizontal="center" paddingTop="xl">
        <Button
          href="/"
          variant="secondary"
          size="m"
          weight="default"
        >
          Back to Home
        </Button>
      </Flex>
    </Column>
  );
}
