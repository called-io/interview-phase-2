import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { cleanup, render, screen, waitFor } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';

import { App } from './App';

const members = [
    {
        id: 1,
        name: 'Ava Martinez',
        email: 'ava@example.com',
        phone: '555-0101',
        status: 'active',
        assigned_to: 'Jason',
        last_contacted_at: '2026-05-20T12:00:00Z',
        created_at: '2026-05-01T12:00:00Z',
    },
    {
        id: 2,
        name: 'Ben Johnson',
        email: 'ben@example.com',
        phone: '555-0102',
        status: 'needs_follow_up',
        assigned_to: 'Mia',
        last_contacted_at: null,
        created_at: '2026-05-01T12:00:00Z',
    },
];

const activities = [
    {
        id: 1,
        title: 'Sunday Worship Service',
        description: 'Weekly gathering for worship and teaching.',
        location: 'Main Sanctuary',
        starts_at: '2026-05-24T10:00:00Z',
    },
];

function renderApp() {
    const queryClient = new QueryClient({
        defaultOptions: {
            queries: { retry: false },
            mutations: { retry: false },
        },
    });

    return render(
        <QueryClientProvider client={queryClient}>
            <App />
        </QueryClientProvider>,
    );
}

describe('App', () => {
    beforeEach(() => {
        vi.stubGlobal(
            'fetch',
            vi.fn((input: RequestInfo | URL) => {
                const url = String(input);

                if (url.includes('/members/1/notes')) {
                    return Promise.resolve(
                        new Response(JSON.stringify([]), {
                            status: 200,
                            headers: { 'Content-Type': 'application/json' },
                        }),
                    );
                }

                if (url.includes('/activities')) {
                    return Promise.resolve(
                        new Response(JSON.stringify(activities), {
                            status: 200,
                            headers: { 'Content-Type': 'application/json' },
                        }),
                    );
                }

                return Promise.resolve(
                    new Response(JSON.stringify(members), {
                        status: 200,
                        headers: { 'Content-Type': 'application/json' },
                    }),
                );
            }),
        );
    });

    afterEach(() => {
        cleanup();
        vi.unstubAllGlobals();
    });

    it('renders members from the API', async () => {
        renderApp();

        expect(await screen.findAllByText('Ava Martinez')).toHaveLength(2);
        expect(screen.getByText('Ben Johnson')).toBeInTheDocument();
    });

    it('sends the selected status filter to the API', async () => {
        const user = userEvent.setup();
        renderApp();

        await screen.findAllByText('Ava Martinez');
        await user.selectOptions(screen.getByLabelText('Filter by status'), 'needs_follow_up');

        await waitFor(() => {
            expect(fetch).toHaveBeenCalledWith(
                expect.stringContaining('status=needs_follow_up'),
                expect.any(Object),
            );
        });
    });
});
