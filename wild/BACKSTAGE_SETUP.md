# Backstage Custom Action - Setup Guide

## Overview
This guide covers:
1. Creating a new Backstage instance
2. Creating a custom action with ID `my:custom:action`
3. Adding the custom action to the example template

## Prerequisites
- Node.js 18 or later
- Yarn (Classic - v1.x)
- Git

## Part 1: Create New Backstage Instance

### Step 1: Install Backstage CLI
```bash
npm install -g @backstage/create-app
```

### Step 2: Create Backstage App
```bash
# This creates a new Backstage instance
npx @backstage/create-app@latest

# When prompted, enter:
# App name: oldmutual-backstage
```

This will create a directory structure:
```
oldmutual-backstage/
├── packages/
│   ├── app/          # Frontend
│   └── backend/      # Backend
├── plugins/          # Custom plugins (we'll add our action here)
└── package.json
```

### Step 3: Navigate to the directory
```bash
cd oldmutual-backstage
```

## Part 2: Create Custom Action

### Step 1: Create Custom Action Plugin

```bash
# From the root of your Backstage app
yarn new --select scaffolder-module
```

When prompted:
- Plugin ID: `custom-actions`
- Owner: `[your-name]`

This creates: `plugins/scaffolder-backend-module-custom-actions/`

### Step 2: Navigate to the Plugin
```bash
cd plugins/scaffolder-backend-module-custom-actions
```

### Step 3: Create the Custom Action File

Create `src/actions/createFile.ts`:

```typescript
import { createTemplateAction } from '@backstage/plugin-scaffolder-node';
import fs from 'fs-extra';
import path from 'path';

export const createFileAction = () => {
  return createTemplateAction<{
    filename: string;
    content: string;
  }>({
    id: 'my:custom:action',
    description: 'Creates a new file in the temporary workspace',
    schema: {
      input: {
        type: 'object',
        required: ['filename', 'content'],
        properties: {
          filename: {
            title: 'File Name',
            description: 'Name of the file to create',
            type: 'string',
          },
          content: {
            title: 'File Content',
            description: 'Content to write to the file',
            type: 'string',
          },
        },
      },
    },
    async handler(ctx) {
      const { filename, content } = ctx.input;
      
      // Create file in the workspace directory
      const filePath = path.join(ctx.workspacePath, filename);
      
      ctx.logger.info(`Creating file: ${filePath}`);
      
      await fs.writeFile(filePath, content, 'utf-8');
      
      ctx.logger.info(`File created successfully: ${filename}`);
    },
  });
};
```

### Step 4: Export the Action

Edit `src/actions/index.ts`:

```typescript
export { createFileAction } from './createFile';
```

### Step 5: Register the Action in the Module

Edit `src/module.ts`:

```typescript
import { createBackendModule } from '@backstage/backend-plugin-api';
import { scaffolderActionsExtensionPoint } from '@backstage/plugin-scaffolder-node/alpha';
import { createFileAction } from './actions';

export const scaffolderModuleCustomActions = createBackendModule({
  pluginId: 'scaffolder',
  moduleId: 'custom-actions',
  register(env) {
    env.registerInit({
      deps: {
        scaffolder: scaffolderActionsExtensionPoint,
      },
      async init({ scaffolder }) {
        scaffolder.addActions(createFileAction());
      },
    });
  },
});
```

### Step 6: Install the Module in Backend

Navigate back to root and edit `packages/backend/src/index.ts`:

Add the import:
```typescript
import { scaffolderModuleCustomActions } from '@internal/plugin-scaffolder-backend-module-custom-actions';
```

Add to backend initialization:
```typescript
backend.add(scaffolderModuleCustomActions());
```

## Part 3: Update Example Template

### Step 1: Locate Example Template

Find the example template at:
```
examples/template/template.yaml
```

### Step 2: Replace with Custom Action Template

Replace the entire `template.yaml` content with:

```yaml
apiVersion: scaffolder.backstage.io/v1beta3
kind: Template
metadata:
  name: example-template
  title: Example Template with Custom Action
  description: Template using the custom file creation action
  tags:
    - recommended
    - example
spec:
  owner: user:guest
  type: service

  parameters:
    - title: File Information
      required:
        - filename
        - content
      properties:
        filename:
          title: Filename
          type: string
          description: Name of the file to create
          default: 'custom-file.txt'
        content:
          title: File Content
          type: string
          description: Content to write to the file
          ui:widget: textarea
          default: 'This file was created by my:custom:action'

  steps:
    - id: create-file
      name: Create Custom File
      action: my:custom:action
      input:
        filename: ${{ parameters.filename }}
        content: ${{ parameters.content }}

  output:
    text:
      - title: Summary
        content: |
          File **${{ parameters.filename }}** has been created successfully!
```

## Part 4: Build and Run

### Step 1: Install Dependencies
```bash
# From root directory
yarn install
```

### Step 2: Build the Backend
```bash
yarn build:backend
```

### Step 3: Start Backstage
```bash
yarn dev
```

### Step 4: Access Backstage
Open browser to: `http://localhost:3000`

### Step 5: Test the Custom Action

1. Navigate to "Create" in the sidebar
2. Find "Example Template with Custom Action"
3. Click "Choose"
4. Fill in:
   - Filename: `test-file.txt`
   - Content: `Hello from custom action!`
5. Click through the wizard
6. The custom action will create the file in the temp workspace

## Verification

To verify the custom action is registered:

1. Check backend logs for:
   ```
   [INFO] Registered action: my:custom:action
   ```

2. Run the template and check for:
   ```
   [INFO] Creating file: /tmp/scaffolder-workspace/test-file.txt
   [INFO] File created successfully: test-file.txt
   ```

## Directory Structure After Setup

```
oldmutual-backstage/
├── packages/
│   ├── app/
│   └── backend/
│       └── src/
│           └── index.ts          # Modified to register action
├── plugins/
│   └── scaffolder-backend-module-custom-actions/
│       └── src/
│           ├── actions/
│           │   ├── createFile.ts  # Our custom action
│           │   └── index.ts
│           └── module.ts          # Module registration
├── examples/
│   └── template/
│       └── template.yaml          # Modified template
└── package.json
```

## Troubleshooting

### Action Not Found
- Ensure the module is registered in `backend/src/index.ts`
- Check backend logs for registration confirmation
- Rebuild backend: `yarn build:backend`

### Template Not Showing
- Verify `template.yaml` syntax
- Check the template is in `examples/template/`
- Refresh Backstage UI

### File Not Created
- Check workspace path permissions
- Verify the action handler logic
- Check backend logs for errors

## Testing the Action Programmatically

You can also test the action directly:

```bash
# Install Backstage CLI
npm install -g @backstage/cli

# Run the action
backstage-cli repo test --testPathPattern=createFile
```

## Additional Resources
- [Backstage Documentation](https://backstage.io/docs/)
- [Writing Custom Actions](https://backstage.io/docs/features/software-templates/writing-custom-actions)
- [Software Templates](https://backstage.io/docs/features/software-templates/)

## Summary

✅ Created Backstage instance  
✅ Created custom action with ID `my:custom:action`  
✅ Action creates files in temp workspace  
✅ Modified example template to use only the custom action  
✅ Template is functional and testable  
