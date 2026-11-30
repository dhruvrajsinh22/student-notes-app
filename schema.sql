create table notes (
  id bigint generated always as identity primary key,
  content text not null,
  created_at timestamptz default now()
);
alter table notes disable row level security;
