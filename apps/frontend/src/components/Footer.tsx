import { social } from "@/resources";
import { Column, Flex, IconButton, SmartLink, Text } from "@once-ui-system/core";
import styles from "./Footer.module.scss";

export const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <Flex
      as="footer"
      fillWidth
      padding="8"
      horizontal="center"
      mobileDirection="column"
    >
      <Flex
        className={styles.mobile}
        maxWidth="m"
        paddingY="8"
        paddingX="16"
        gap="16"
        horizontal="space-between"
        vertical="center"
      >
        <Column>
          <Text variant="body-default-s" onBackground="neutral-strong">
            <Text onBackground="neutral-weak">© {currentYear} /</Text>
            <Text onBackground="neutral-weak">
              Built with ❤️ by{" "} <SmartLink href="https://www.github.com/lvndry">lvndry</SmartLink>
            </Text>
          </Text>

        </Column>

        <Flex gap="16">
          <IconButton
            href="mailto:lvndry@proton.me?subject=Kold Feedback"
            icon="message"
            tooltip="Give Feedback"
            size="s"
            variant="ghost"
          />
          {social.map(
            (item) =>
              item.link && (
                <IconButton
                  key={item.name}
                  href={item.link}
                  icon={item.icon}
                  tooltip={item.name}
                  size="s"
                  variant="ghost"
                />
              ),
          )}
          <Text onBackground="neutral-weak">
            <SmartLink href="/credits">Credits</SmartLink>
          </Text>
        </Flex>
      </Flex>
      <Flex height="80" show="s"></Flex>
    </Flex>
  );
};
