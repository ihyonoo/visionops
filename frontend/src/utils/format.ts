import type { Language } from "../i18n/LanguageProvider";


export function localeForLanguage(language: Language): "en-US" | "ko-KR" {
  return language === "en" ? "en-US" : "ko-KR";
}


export function formatDateTime(value: string | null | undefined, language: Language): string {
  if (!value) return "-";
  const date = new Date(value);
  if (Number.isNaN(date.getTime())) return value;
  return new Intl.DateTimeFormat(localeForLanguage(language), {
    dateStyle: "medium",
    timeStyle: "short",
  }).format(date);
}


export function timestamp(value: string | null | undefined): number {
  if (!value) return 0;
  const time = new Date(value).getTime();
  return Number.isFinite(time) ? time : 0;
}


export function formatCount(value: number | null | undefined, language: Language): string {
  return isFiniteNumber(value) ? value.toLocaleString(localeForLanguage(language)) : "0";
}


export function isFiniteNumber(value: unknown): value is number {
  return typeof value === "number" && Number.isFinite(value);
}
