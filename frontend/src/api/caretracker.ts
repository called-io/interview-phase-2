import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';

export type MemberStatus = 'new' | 'active' | 'needs_follow_up' | 'inactive';

export type Member = {
    id: number;
    name: string;
    email: string;
    phone: string;
    status: MemberStatus;
    assigned_to: string;
    last_contacted_at: string | null;
    created_at: string;
};

export type CareNote = {
    id: number;
    member_id: number;
    body: string;
    created_at: string;
};

export type Activity = {
    id: number;
    title: string;
    description: string;
    location: string;
    starts_at: string;
};

type MemberFilters = {
    search: string;
    status: string;
};

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '/api';

async function request<T>(path: string, options?: RequestInit): Promise<T> {
    const response = await fetch(`${API_BASE_URL}${path}`, {
        headers: {
            'Content-Type': 'application/json',
            ...options?.headers,
        },
        ...options,
    });

    if (!response.ok) {
        throw new Error(`Request failed with status ${response.status}`);
    }

    return response.json() as Promise<T>;
}

export const memberStatuses: { value: MemberStatus; label: string }[] = [
    { value: 'new', label: 'New' },
    { value: 'active', label: 'Active' },
    { value: 'needs_follow_up', label: 'Needs Follow Up' },
    { value: 'inactive', label: 'Inactive' },
];

export function getStatusLabel(status: MemberStatus): string {
    return memberStatuses.find((item) => item.value === status)?.label || status;
}

export function useMembers(filters: MemberFilters) {
    return useQuery({
        queryKey: ['members', filters],
        queryFn: () => {
            const params = new URLSearchParams();

            if (filters.search.trim()) {
                params.set('search', filters.search.trim());
            }

            if (filters.status) {
                params.set('status', filters.status);
            }

            const query = params.toString();
            return request<Member[]>(`/members${query ? `?${query}` : ''}`);
        },
    });
}

export function useCareNotes(memberId?: number) {
    return useQuery({
        queryKey: ['members', memberId, 'notes'],
        enabled: Boolean(memberId),
        queryFn: () => request<CareNote[]>(`/members/${memberId}/notes`),
    });
}

export function useUpdateMember() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: ({ id, ...payload }: Partial<Member> & { id: number }) =>
            request<Member>(`/members/${id}`, {
                method: 'PATCH',
                body: JSON.stringify(payload),
            }),
        onSuccess: async (member) => {
            await queryClient.invalidateQueries({ queryKey: ['members'] });
            queryClient.setQueryData(['members', member.id], member);
        },
    });
}

export function useCreateCareNote() {
    const queryClient = useQueryClient();

    return useMutation({
        mutationFn: ({ memberId, body }: { memberId: number; body: string }) =>
            request<CareNote>(`/members/${memberId}/notes`, {
                method: 'POST',
                body: JSON.stringify({ body }),
            }),
        onSuccess: async (_note, variables) => {
            await queryClient.invalidateQueries({ queryKey: ['members', variables.memberId, 'notes'] });
        },
    });
}

export function useActivities() {
    // TODO(candidate): Replace the placeholder below with real logic
    return { data: undefined, isLoading: false, isError: false } as {
        data: Activity[] | undefined;
        isLoading: boolean;
        isError: boolean;
    };
}

