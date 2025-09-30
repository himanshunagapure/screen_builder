import { Component, EventEmitter, Output, inject } from '@angular/core';
import { FormsModule } from '@angular/forms';
// icons removed to simplify build
import { ApiService, ThemePreferences, GenerateScreenResponse } from '../../services/api.service';

@Component({
  selector: 'app-left-panel',
  standalone: true,
  imports: [FormsModule],
  template: `
    <div class="h-full flex flex-col gap-4">
      <div>
        <label class="block text-sm font-medium text-gray-700 mb-2">Describe your screen...</label>
        <div class="relative">
          <textarea [(ngModel)]="prompt" rows="6" class="w-full rounded-xl border border-gray-200 focus:border-primary focus:ring-2 focus:ring-primary/20 p-3" placeholder="e.g., A dashboard with a KPI header, a line chart, and a data table"></textarea>
          <span class="w-4 h-4 text-primary absolute right-3 top-3" aria-hidden="true">✨</span>
        </div>
        <button (click)="onGenerate()" [disabled]="loading" class="mt-3 w-full bg-gradient-to-r from-blue-600 to-blue-500 text-white font-medium rounded-xl py-2.5 hover:brightness-110 transition disabled:opacity-50">
          {{ loading ? 'Generating…' : 'Generate Screen' }}
        </button>
      </div>

      <div class="divide-y rounded-xl border border-gray-200 bg-white shadow-soft">
        <details class="p-4" open>
          <summary class="cursor-pointer font-medium text-gray-800">Theme Settings</summary>
          <div class="mt-4 grid grid-cols-2 gap-3">
            <label class="text-sm text-gray-600">Primary<input type="color" [(ngModel)]="theme.primary_color" class="block w-full h-9 border rounded"></label>
            <label class="text-sm text-gray-600">Secondary<input type="color" [(ngModel)]="theme.secondary_color" class="block w-full h-9 border rounded"></label>
            <label class="text-sm text-gray-600">Accent<input type="color" [(ngModel)]="theme.accent_color" class="block w-full h-9 border rounded"></label>
            <label class="text-sm text-gray-600">Background<input type="color" [(ngModel)]="theme.background_color" class="block w-full h-9 border rounded"></label>
          </div>
        </details>
        <details class="p-4">
          <summary class="cursor-pointer font-medium text-gray-800">Widget Library</summary>
          <div class="mt-3 grid grid-cols-4 gap-2 text-xs">
            <div class="p-2 bg-gray-50 rounded-lg border text-center">Form</div>
            <div class="p-2 bg-gray-50 rounded-lg border text-center">Table</div>
            <div class="p-2 bg-gray-50 rounded-lg border text-center">Chart</div>
            <div class="p-2 bg-gray-50 rounded-lg border text-center">Button</div>
            <div class="p-2 bg-gray-50 rounded-lg border text-center">Nav</div>
          </div>
        </details>
        <details class="p-4">
          <summary class="cursor-pointer font-medium text-gray-800">Screen Properties</summary>
          <div class="mt-3 flex items-center gap-2 text-sm">
            <label class="flex items-center gap-2"><input type="radio" name="device" [(ngModel)]="device" value="mobile"> Mobile</label>
            <label class="flex items-center gap-2"><input type="radio" name="device" [(ngModel)]="device" value="tablet"> Tablet</label>
            <label class="flex items-center gap-2"><input type="radio" name="device" [(ngModel)]="device" value="desktop"> Desktop</label>
          </div>
        </details>
      </div>
    </div>
  `,
  styles: ``
})
export class LeftPanelComponent {
  private readonly api = inject(ApiService);

  @Output() generated = new EventEmitter<GenerateScreenResponse>();
  @Output() log = new EventEmitter<string>();

  prompt = '';
  loading = false;
  device: 'mobile' | 'tablet' | 'desktop' = 'desktop';
  theme: ThemePreferences = {
    primary_color: '#2563EB',
    secondary_color: '#E5E7EB',
    accent_color: '#14B8A6',
    background_color: '#F8FAFC',
    text_color: '#111827',
    font_family: 'Inter',
  };

  onGenerate() {
    if (!this.prompt.trim()) return;
    this.loading = true;
    const startedAt = new Date();
    this.log.emit(`[${startedAt.toLocaleTimeString()}] → POST /generate-screen`);
    this.api.generateScreen({ prompt: this.prompt, theme_preferences: this.theme }).subscribe({
      next: (res) => {
        const endedAt = new Date();
        this.log.emit(`[${endedAt.toLocaleTimeString()}] ← 200 OK (generate-screen)`);
        this.generated.emit(res);
        this.loading = false;
      },
      error: (err) => {
        const endedAt = new Date();
        this.log.emit(`[${endedAt.toLocaleTimeString()}] ← ERROR (generate-screen)`);
        this.generated.emit({ success: false, error: 'Request failed' });
        this.loading = false;
      },
    });
  }
}
