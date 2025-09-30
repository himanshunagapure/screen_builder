import { Injectable, inject } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';

export interface ThemePreferences {
  primary_color: string;
  secondary_color: string;
  accent_color: string;
  background_color: string;
  text_color: string;
  font_family: string;
}

export interface GenerateScreenRequest {
  prompt: string;
  theme_preferences: ThemePreferences;
}

export interface GenerateScreenResponse {
  success: boolean;
  screen_spec?: unknown;
  components?: unknown[];
  error?: string;
}

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private readonly http = inject(HttpClient);
  private readonly baseUrl = 'http://localhost:8000';

  generateScreen(payload: GenerateScreenRequest): Observable<GenerateScreenResponse> {
    return this.http.post<GenerateScreenResponse>(`${this.baseUrl}/generate-screen`, payload);
  }
}
