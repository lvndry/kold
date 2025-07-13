import { env } from '@/utils/env';
import { NextResponse } from 'next/server';

export async function GET() {
  try {
    // Make a real request to the backend to check if it's up
    const response = await fetch(`${env.BACKEND_API_URL}/ping`, {
      method: 'GET',
      headers: {
        'Content-Type': 'application/json',
      },
    });

    if (!response.ok) {
      throw new Error(`Backend responded with status: ${response.status}`);
    }

    const data = await response.json();

    return NextResponse.json(
      {
        status: 'ok',
        message: 'Backend API is up and running',
        backend: data,
        timestamp: new Date().toISOString()
      },
      { status: 200 }
    );
  } catch (error) {
    console.error('Backend health check failed:', error);
    return NextResponse.json(
      {
        status: 'error',
        message: 'Backend API is not responding',
        error: error instanceof Error ? error.message : 'Unknown error',
        timestamp: new Date().toISOString()
      },
      { status: 503 }
    );
  }
}
