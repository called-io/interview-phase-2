import { FormEvent, useMemo, useState } from 'react';

import {
    getStatusLabel,
    Member,
    memberStatuses,
    useActivities,
    useCareNotes,
    useCreateCareNote,
    useMembers,
    useUpdateMember,
} from './api/caretracker';
import styles from './App.module.css';

function formatDate(value: string | null): string {
    if (!value) {
        return 'Not contacted yet';
    }

    return new Intl.DateTimeFormat(undefined, {
        month: 'short',
        day: 'numeric',
        year: 'numeric',
    }).format(new Date(value));
}

export function App() {
    const [search, setSearch] = useState('');
    const [status, setStatus] = useState('');
    const [selectedMemberId, setSelectedMemberId] = useState<number | null>(null);
    const membersQuery = useMembers({ search, status });

    const members = membersQuery.data || [];
    const selectedMember = useMemo(
        () => members.find((member) => member.id === selectedMemberId) || members[0],
        [members, selectedMemberId],
    );

    return (
        <main className={styles.app}>
            <div className={styles.shell}>
                <header className={styles.header}>
                    <p className={styles.eyebrow}>Interview Starter</p>
                    <h1 className={styles.title}>Ministry Care Tracker</h1>
                </header>

                <section className={styles.panel} aria-labelledby="member-list-title">
                    <div className={styles.panelHeader}>
                        <h2 className={styles.panelTitle} id="member-list-title">Members</h2>
                        <span>{members.length} shown</span>
                    </div>

                    <div className={styles.filters}>
                        <input
                            className={styles.input}
                            value={search}
                            onChange={(event) => setSearch(event.target.value)}
                            placeholder="Search name, email, or leader"
                            aria-label="Search members"
                        />
                        <select
                            className={styles.select}
                            value={status}
                            onChange={(event) => setStatus(event.target.value)}
                            aria-label="Filter by status"
                        >
                            <option value="">All statuses</option>
                            {memberStatuses.map((item) => (
                                <option key={item.value} value={item.value}>
                                    {item.label}
                                </option>
                            ))}
                        </select>
                    </div>

                    {membersQuery.isLoading && <div className={styles.emptyList}>Loading members...</div>}
                    {membersQuery.isError && <div className={styles.error}>Unable to load members.</div>}
                    {!membersQuery.isLoading && !membersQuery.isError && members.length === 0 && (
                        <div className={styles.emptyList}>No members match these filters.</div>
                    )}

                    <div className={styles.memberList}>
                        {members.map((member) => (
                            <button
                                className={`${styles.memberRow} ${
                                    selectedMember?.id === member.id ? styles.memberRowActive : ''
                                }`}
                                key={member.id}
                                type="button"
                                onClick={() => setSelectedMemberId(member.id)}
                            >
                                <span>
                                    <p className={styles.memberName}>{member.name}</p>
                                    <p className={styles.memberMeta}>
                                        <span>{member.email}</span>
                                        <span>Leader: {member.assigned_to || 'Unassigned'}</span>
                                        <span>Last contacted: {formatDate(member.last_contacted_at)}</span>
                                    </p>
                                </span>
                                <span className={styles.badge}>{getStatusLabel(member.status)}</span>
                            </button>
                        ))}
                    </div>
                </section>

                <MemberDetail member={selectedMember} />

                <ActivitiesPanel />
            </div>
        </main>
    );
}

function ActivitiesPanel() {
    const activitiesQuery = useActivities();
    const activities = activitiesQuery.data || [];
    const [selectedId, setSelectedId] = useState<number | null>(null);
    const selected = activities.find((a) => a.id === selectedId);

    return (
        <section className={styles.activitiesPanel} aria-labelledby="activities-title">
            <div className={styles.panelHeader}>
                <h2 className={styles.panelTitle} id="activities-title">This Week</h2>
                {/* TODO(candidate) show the number of activities */}
            </div>

            {activitiesQuery.isLoading && <div className={styles.emptyList}>Loading activities...</div>}
            {activitiesQuery.isError && <div className={styles.error}>Unable to load activities.</div>}
            {!activitiesQuery.isLoading && !activitiesQuery.isError && activities.length === 0 && (
                <div className={styles.emptyList}>No upcoming activities yet.</div>
            )}

            <ul className={styles.activityList}>
                {/* TODO(candidate): display each activity.*/}
            </ul>

            {selected && <div className={styles.activityDetail}> /* TODO(candidate): show the selected activity's description */</div>}
        </section>
    );
}

function MemberDetail({ member }: { member?: Member }) {
    const [noteBody, setNoteBody] = useState('');
    const notesQuery = useCareNotes(member?.id);
    const updateMember = useUpdateMember();
    const createNote = useCreateCareNote();

    if (!member) {
        return (
            <aside className={styles.panel}>
                <div className={styles.emptyDetail}>Select a member to see details.</div>
            </aside>
        );
    }

    const handleStatusChange = (status: string) => {
        updateMember.mutate({ id: member.id, status: status as Member['status'] });
    };

    const handleAddNote = (event: FormEvent<HTMLFormElement>) => {
        event.preventDefault();

        const body = noteBody.trim();
        if (!body) {
            return;
        }

        createNote.mutate(
            { memberId: member.id, body },
            {
                onSuccess: () => setNoteBody(''),
            },
        );
    };

    return (
        <aside className={styles.panel} aria-labelledby="member-detail-title">
            <div className={styles.panelHeader}>
                <h2 className={styles.panelTitle} id="member-detail-title">{member.name}</h2>
                <span className={styles.badge}>{getStatusLabel(member.status)}</span>
            </div>

            <div className={styles.detailBody}>
                <div className={styles.fieldGrid}>
                    <p className={styles.value}>Email: {member.email}</p>
                    <p className={styles.value}>Phone: {member.phone || 'No phone listed'}</p>
                    <p className={styles.value}>Assigned leader: {member.assigned_to || 'Unassigned'}</p>
                    <p className={styles.value}>Last contacted: {formatDate(member.last_contacted_at)}</p>
                </div>

                <label className={styles.label}>
                    Status
                    <select
                        className={styles.select}
                        value={member.status}
                        onChange={(event) => handleStatusChange(event.target.value)}
                        disabled={updateMember.isPending}
                    >
                        {memberStatuses.map((item) => (
                            <option key={item.value} value={item.value}>
                                {item.label}
                            </option>
                        ))}
                    </select>
                </label>

                <form className={styles.noteForm} onSubmit={handleAddNote}>
                    <label className={styles.label}>
                        Add care note
                        <textarea
                            className={styles.textarea}
                            value={noteBody}
                            onChange={(event) => setNoteBody(event.target.value)}
                            placeholder="Write a short follow-up note"
                        />
                    </label>
                    <button className={styles.button} type="submit" disabled={createNote.isPending}>
                        Add Note
                    </button>
                </form>

                <section className={styles.notes} aria-label="Care notes">
                    {notesQuery.isLoading && <p className={styles.value}>Loading notes...</p>}
                    {notesQuery.data?.length === 0 && <p className={styles.value}>No notes yet.</p>}
                    {notesQuery.data?.map((note) => (
                        <article className={styles.note} key={note.id}>
                            <p className={styles.noteText}>{note.body}</p>
                            <time className={styles.noteDate}>{formatDate(note.created_at)}</time>
                        </article>
                    ))}
                </section>
            </div>
        </aside>
    );
}

