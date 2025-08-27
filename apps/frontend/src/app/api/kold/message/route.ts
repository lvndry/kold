import { env } from '@/utils/env';
import { NextRequest, NextResponse } from 'next/server';

type MessageType = "hiring" | "job_seeking" | "cold_introduction";

interface MessageRequest {
  profile_url: string;
  type: MessageType;
}

export async function POST(request: NextRequest) {
  try {
    const body: MessageRequest = await request.json();

    // Validate the request
    if (!body.profile_url || !body.type) {
      return NextResponse.json(
        { error: 'Missing required fields: profile_url and type' },
        { status: 400 }
      );
    }

    // Validate the message type
    const validTypes: MessageType[] = ["hiring", "job_seeking", "cold_introduction"];
    if (!validTypes.includes(body.type)) {
      return NextResponse.json(
        { error: 'Invalid message type' },
        { status: 400 }
      );
    }

    // Validate LinkedIn URL format
    if (!body.profile_url.includes('linkedin.com/in/')) {
      return NextResponse.json(
        { error: 'Invalid LinkedIn profile URL' },
        { status: 400 }
      );
    }

    const response = await fetch(`${env.BACKEND_API_URL}/kold/message`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        profile_url: body.profile_url,
        type: body.type,
      }),
      signal: AbortSignal.timeout(5 * 60 * 1000), // 5 minutes timeout
    });

    if (!response.ok) {
      throw new Error(`Backend request failed: ${response.status}`);
    }

    const data = await response.json();
    return NextResponse.json(data);

  } catch (error) {
    const errorMessage = (error as { detail: string; }).detail;
    console.error('Error processing message request:', error);
    return NextResponse.json(
      { error: errorMessage },
      { status: 500 }
    );
  }
}
