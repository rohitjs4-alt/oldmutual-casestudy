import { createBackendModule } from '@backstage/backend-plugin-api';
import { scaffolderActionsExtensionPoint } from '@backstage/plugin-scaffolder-node/alpha';
import { createFileAction } from './createFile';

/**
 * Backstage backend module that registers the custom file creation action
 */
export const scaffolderModuleCustomActions = createBackendModule({
  pluginId: 'scaffolder',
  moduleId: 'custom-actions',
  register(env) {
    env.registerInit({
      deps: {
        scaffolder: scaffolderActionsExtensionPoint,
      },
      async init({ scaffolder }) {
        // Register our custom action
        scaffolder.addActions(createFileAction());
      },
    });
  },
});

export default scaffolderModuleCustomActions;
