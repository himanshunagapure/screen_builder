import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
// icons removed to simplify build

@Component({
  selector: 'app-center-preview',
  standalone: true,
  imports: [CommonModule],
  template: `
    <div class="h-full flex flex-col gap-3">
      <div class="flex items-center justify-between bg-white rounded-xl border p-2 shadow-soft">
        <div class="flex items-center gap-2 text-sm">
          <button class="px-2 py-1 rounded hover:bg-gray-100" [class.bg-gray-100]="mode==='edit'" (click)="mode='edit'">✏️ Edit Mode</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100" [class.bg-gray-100]="mode==='preview'" (click)="mode='preview'">👁️ Preview Mode</button>
          <button class="ml-3 px-2 py-1 rounded hover:bg-gray-100" (click)="grid = !grid"># Grid</button>
        </div>
        <div class="flex items-center gap-2 text-sm">
          <button class="px-2 py-1 rounded hover:bg-gray-100" (click)="setZoom(0.5)">50%</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100" (click)="setZoom(1)">100%</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100" (click)="setZoom(1.5)">150%</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100">➖</button>
          <button class="px-2 py-1 rounded hover:bg-gray-100">➕</button>
        </div>
      </div>

      <div class="flex-1 bg-gray-50 rounded-xl border relative overflow-auto">
        <div class="absolute right-3 top-3 z-10 flex gap-2">
          <button class="px-2 py-1 rounded bg-white border shadow-soft">📱</button>
          <button class="px-2 py-1 rounded bg-white border shadow-soft">📟</button>
          <button class="px-2 py-1 rounded bg-white border shadow-soft">🖥️</button>
        </div>

        <div class="w-full h-full flex items-center justify-center p-6">
          <div class="bg-white rounded-[16px] border shadow-soft relative" style="width: 1200px; height: 800px">
            <div class="absolute inset-0 pointer-events-none" *ngIf="grid"
                style="background-size: 20px 20px; background-image: linear-gradient(to right, rgba(0,0,0,0.05) 1px, transparent 1px), linear-gradient(to bottom, rgba(0,0,0,0.05) 1px, transparent 1px);"></div>
            <div class="h-12 border-b flex items-center justify-between px-4">
              <div class="font-medium text-gray-800">Generated Screen</div>
              <div class="text-xs text-gray-500">Zoom controls simulate here</div>
            </div>
            <div class="p-6 text-gray-500 text-sm">
              Live preview placeholder. Interactive elements would highlight on hover.
            </div>
          </div>
        </div>
      </div>
    </div>
  `,
  styles: ``
})
export class CenterPreviewComponent {
  mode: 'edit' | 'preview' = 'edit';
  grid = false;
  zoom = 1;
  setZoom(v: number) { this.zoom = v; }

  @Input() screenSpec: unknown;
}
