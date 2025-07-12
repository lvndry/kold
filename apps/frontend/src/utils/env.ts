interface EnvironmentVariables {
  BACKEND_API_URL: string;
  NODE_ENV: string;
}

function validateEnvironment(): EnvironmentVariables {
  const requiredEnvVars = {
    BACKEND_API_URL: process.env.BACKEND_API_URL,
    NODE_ENV: process.env.NODE_ENV || 'development',
  };

  const missingVars = Object.entries(requiredEnvVars)
    .filter(([_, value]) => !value)
    .map(([key]) => key);

  if (missingVars.length > 0) {
    throw new Error(
      `Missing required environment variables: ${missingVars.join(', ')}`
    );
  }

  return requiredEnvVars as EnvironmentVariables;
}

export const env = validateEnvironment();
