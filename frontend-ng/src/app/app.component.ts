import { Component, signal } from '@angular/core';
import { RouterOutlet } from '@angular/router';
import { HttpClientModule } from '@angular/common/http';
import { TopNavComponent } from './components/top-nav/top-nav.component';
import { LeftPanelComponent } from './components/left-panel/left-panel.component';
import { CenterPreviewComponent } from './components/center-preview/center-preview.component';
import { RightInspectorComponent } from './components/right-inspector/right-inspector.component';
import { BottomPanelComponent } from './components/bottom-panel/bottom-panel.component';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [
    RouterOutlet,
    HttpClientModule,
    TopNavComponent,
    LeftPanelComponent,
    CenterPreviewComponent,
    RightInspectorComponent,
    BottomPanelComponent,
  ],
  template: `
    <app-top-nav />
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
      <div class="grid grid-cols-12 gap-4 min-h-[calc(100vh-5rem)]">
        <div class="col-span-12 lg:col-span-3">
          <app-left-panel (generated)="handleGenerated($event)" (log)="handleLog($event)" />
        </div>
        <div class="col-span-12 lg:col-span-6">
          <app-center-preview [screenSpec]="screenSpec" />
        </div>
        <div class="col-span-12 lg:col-span-3">
          <app-right-inspector [selected]="null" />
        </div>
      </div>
    </div>
    <app-bottom-panel [logs]="logs" />
  `,
  styles: []
})
export class AppComponent {
  title = 'AI Screen Builder';
  leftPanelOpen = signal(true);
  bottomPanelOpen = signal(false);
  logs: string[] = [];
  screenSpec: unknown = null;

  handleGenerated = (res: any) => {
    this.screenSpec = res?.screen_spec ?? null;
  };

  handleLog = (line: string) => {
    this.logs = [...this.logs, line].slice(-200);
  };
}
