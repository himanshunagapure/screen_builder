import { Component, Input } from '@angular/core';
// icons removed to simplify build

@Component({
  selector: 'app-right-inspector',
  standalone: true,
  imports: [],
  template: `
    <div class="h-full flex flex-col gap-3">
      <div class="bg-white rounded-xl border shadow-soft">
        <div class="border-b px-4 py-2 text-sm font-medium">Properties</div>
        <div class="p-4 text-sm text-gray-600">Select an element to inspect its properties.</div>
      </div>

      <div class="bg-white rounded-xl border shadow-soft">
        <div class="flex gap-2 p-2 border-b text-sm">
          <button class="px-3 py-1 rounded bg-gray-100">Styles</button>
          <button class="px-3 py-1 rounded hover:bg-gray-100">Logic</button>
          <button class="px-3 py-1 rounded hover:bg-gray-100">Data</button>
          <button class="px-3 py-1 rounded hover:bg-gray-100">Comments</button>
        </div>
        <div class="p-4 text-sm text-gray-600">
          Visual flowchart builder placeholder: Validate → API Call → Navigate
        </div>
      </div>

      <div class="flex items-center gap-2">
        <button class="px-3 py-2 rounded bg-white border shadow-soft text-sm flex items-center gap-1">📄 Duplicate</button>
        <button class="px-3 py-2 rounded bg-white border shadow-soft text-sm flex items-center gap-1">🗑️ Delete</button>
        <button class="px-3 py-2 rounded bg-white border shadow-soft text-sm flex items-center gap-1">🔒 Lock</button>
      </div>

      <div class="mt-auto bg-white rounded-xl border shadow-soft p-4">
        <div class="text-sm font-medium mb-1">AI Suggestions</div>
        <ul class="text-xs text-gray-600 list-disc pl-5 space-y-1">
          <li>Use consistent spacing between groups</li>
          <li>Increase contrast of secondary text</li>
          <li>Consider progressive disclosure for advanced filters</li>
        </ul>
      </div>
    </div>
  `,
  styles: ``
})
export class RightInspectorComponent {
  @Input() selected: unknown;
}
