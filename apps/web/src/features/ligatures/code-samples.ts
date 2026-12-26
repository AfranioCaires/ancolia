/** Everyday code in each language, to show the ligatures at work. */
export const SAMPLES = {
  TypeScript: `async function getUsers(): Promise<User[]> {
  const res = await fetch("/api/users");
  if (res.status !== 200) return [];

  const users: User[] = await res.json();
  return users.filter((user) => user.age >= 18);
}`,

  Python: `def fibonacci(n: int) -> list[int]:
    a, b = 0, 1
    result = []

    while len(result) != n:
        result.append(a)
        a, b = b, a + b

    return result`,

  Rust: `use std::collections::HashMap;

fn count_words(text: &str) -> HashMap<&str, usize> {
    let mut counts = HashMap::new();

    for word in text.split_whitespace() {
        *counts.entry(word).or_insert(0) += 1;
    }

    counts
}`,

  Go: `func main() {
    http.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {
        fmt.Fprintln(w, "Hello, world!")
    })

    if err := http.ListenAndServe(":8080", nil); err != nil {
        log.Fatal(err)
    }
}`,

  JSON: `{
  "name": "my-app",
  "version": "1.0.0",
  "private": true,
  "scripts": { "dev": "vite", "build": "vite build" },
  "dependencies": { "react": "^19.0.0" }
}`,
};

export type SampleName = keyof typeof SAMPLES;
export const SAMPLE_NAMES = Object.keys(SAMPLES) as SampleName[];
export const DEFAULT_SAMPLE: SampleName = "TypeScript";
