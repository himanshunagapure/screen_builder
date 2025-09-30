import { Component } from '@angular/core';

@Component({
  selector: 'app-top-nav',
  standalone: true,
  imports: [],
  template: `
    <nav class="w-full bg-white border-b shadow-soft">
      <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 h-16 flex items-center justify-between">
        <div class="flex items-center gap-3">
          <div class="w-8 h-8 rounded-xl bg-primary/10 flex items-center justify-center text-primary font-bold">AI</div>
          <div class="text-xl font-semibold text-gray-900">AI Screen Builder</div>
          <div class="hidden md:flex ml-8 gap-6 text-sm text-gray-600">
            <button class="hover:text-gray-900">My Projects</button>
            <button class="hover:text-gray-900">Templates</button>
            <button class="hover:text-gray-900">Components Library</button>
            <button class="hover:text-gray-900">Settings</button>
          </div>
        </div>
        <div class="flex items-center gap-4">
          <span class="text-gray-600" aria-hidden="true">🔔</span>
          <div class="w-8 h-8 rounded-full bg-gray-200 overflow-hidden flex items-center justify-center">
            <span class="text-gray-600" aria-hidden="true">👤</span>
          </div>
        </div>
      </div>
    </nav>
  `,
  styles: ``
})
export class TopNavComponent {

}
