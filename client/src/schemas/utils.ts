// This helper function takes a dictionary like { KEY: "Value" } and returns ["Value"],
// which is the format z.enum() requires. It also handles TypeScript's non-empty array requirement.
export function getEnumValues(enumObject: Record<string, string | number>): [string, ...string[]] {
    // We filter for strings only, as z.enum works with strings.
    const values = Object.values(enumObject).filter(v => typeof v === 'string') as string[];
    if (values.length === 0) {
        throw new Error("Schema Error: Enum object must contain at least one string value for z.enum().");
    }
    return values as [string, ...string[]];
}