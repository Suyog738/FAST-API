import { getApiBaseUrl } from "./config";
import type { CategoryDto, ExerciseListItemDto, ExerciseDetailDto } from "../types";

async function handleJson<T>(res: Response): Promise<T> {
  if (!res.ok) {
    throw new Error(`Request failed: ${res.status} ${res.statusText}`);
  }
  return res.json() as Promise<T>;
}

export async function getCategories(): Promise<CategoryDto[]> {
  const url = `${getApiBaseUrl()}/api/categories`;
  const res = await fetch(url);
  return handleJson<CategoryDto[]>(res);
}

export async function getCategoryById(id: number): Promise<CategoryDto | null> {
  const url = `${getApiBaseUrl()}/api/categories/${id}`;
  const res = await fetch(url);

  if (res.status === 404) return null;
  return handleJson<CategoryDto>(res);
}

export async function getExercises(): Promise<ExerciseListItemDto[]> {
  const url = `${getApiBaseUrl()}/api/exercises`;
  const res = await fetch(url);
  return handleJson<ExerciseListItemDto[]>(res);
}

export async function getExerciseById(id: number): Promise<ExerciseDetailDto | null> {
  const url = `${getApiBaseUrl()}/api/exercises/${id}`;
  const res = await fetch(url);

  if (res.status === 404) return null;
  return handleJson<ExerciseDetailDto>(res);
}