import { Component, Input } from '@angular/core';
// icons removed to simplify build

@Component({
  selector: 'app-bottom-panel',
  standalone: true,
  imports: [],
  template: `
    <div class="bg-white border-t shadow-soft rounded-t-xl">
      <div class="flex items-center justify-between px-4 h-12 border-b">
        <div class="text-sm font-medium">API Console & Debugger</div>
        <div class="flex items-center gap-2">
          <button class="px-3 py-1.5 rounded bg-white border shadow-soft text-sm flex items-center gap-1">⬇️ Export</button>
          <button class="px-3 py-1.5 rounded bg-white border shadow-soft text-sm flex items-center gap-1">💾 Save as Draft</button>
          <button class="px-3 py-1.5 rounded bg-primary text-white text-sm flex items-center gap-1">🚀 Make Live</button>
        </div>
      </div>
      <div class="p-4 grid grid-cols-3 gap-4">
        <div class="col-span-2">
          <div class="text-xs text-gray-600 mb-1">Console</div>
          <div class="h-40 bg-gray-50 rounded-lg border p-2 text-xs font-mono text-gray-700 overflow-auto">
            <pre class="whitespace-pre-wrap">{{ logs.join('\n') }}</pre>
          </div>
        </div>
        <div>
          <div class="text-xs text-gray-600 mb-1">Test Data Generator</div>
          <div class="h-40 bg-gray-50 rounded-lg border p-2 text-xs text-gray-700">
Name, Email, Amount, Date
          </div>
        </div>
      </div>
    </div>
  `,
  styles: ``
})
export class BottomPanelComponent {
  @Input() logs: string[] = [];
}
